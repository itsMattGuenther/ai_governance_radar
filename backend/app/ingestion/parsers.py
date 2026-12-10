"""Feed/API parsers → NormalizedItem list. No structured HTML scraping (DEC-020)."""

import hashlib
import html
import re
from dataclasses import dataclass, field
from datetime import UTC, datetime
from time import struct_time
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

import feedparser
import nh3


@dataclass
class NormalizedItem:
    url: str
    canonical_url: str
    title: str
    excerpt: str | None
    published_at: datetime | None
    content_hash: str
    raw_metadata: dict = field(default_factory=dict)


_TRACKING_PARAMS = {"utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content",
                    "utm_id", "fbclid", "gclid", "mc_cid", "mc_eid", "ref", "source"}

EXCERPT_MAX = 500


def canonicalize_url(url: str) -> str:
    """Normalize URL for dedupe: lowercase scheme/host, drop fragment + trackers."""
    p = urlparse(url.strip())
    query = urlencode(
        [(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True)
         if k.lower() not in _TRACKING_PARAMS]
    )
    path = p.path.rstrip("/") or "/"
    return urlunparse((p.scheme.lower(), (p.netloc or "").lower(), path, p.params, query, ""))


def sanitize_text(html_or_text: str) -> str:
    """Strip ALL markup → plain text with entities decoded ("&amp;" → "&"), whitespace
    collapsed. Excerpts are data, not markup: React renders them as text.

    nh3 returns HTML, so its output is unescaped. Markup that arrives entity-encoded
    ("&lt;script&gt;") becomes real tags on unescaping, so cleaning repeats until the
    text stops changing: encoded markup is stripped like any other, never shown.
    """
    text = html_or_text
    for _ in range(3):
        cleaned = html.unescape(nh3.clean(text, tags=set()))  # no tags allowed → text only
        if cleaned == text:
            break
        text = cleaned
    return re.sub(r"\s+", " ", text).strip()


def make_excerpt(raw: str | None) -> str | None:
    if not raw:
        return None
    text = sanitize_text(raw)
    if not text:
        return None
    if len(text) > EXCERPT_MAX:
        text = text[: EXCERPT_MAX - 1].rsplit(" ", 1)[0] + "…"
    return text


def content_hash(title: str, body: str | None) -> str:
    normalized = re.sub(r"\s+", " ", f"{title} {body or ''}".strip().lower())
    return hashlib.sha256(normalized.encode()).hexdigest()


def _struct_to_dt(st: struct_time | None) -> datetime | None:
    if st is None:
        return None
    try:
        return datetime(*st[:6], tzinfo=UTC)
    except (ValueError, TypeError):
        return None


def report_group(text: str | None, pattern: str | None) -> str | None:
    """The source's own key for "these reports describe the same event", read with a
    pattern from the source's config. The AI Incident Database ends each description
    with its citation link, https://incidentdatabase.ai/cite/<incident>#<report>, so
    its pattern captures the incident number."""
    if not text or not pattern:
        return None
    match = re.search(pattern, text)
    return match.group(1) if match else None


def parse_feed(
    content: bytes, base_url: str, group_pattern: str | None = None
) -> list[NormalizedItem]:
    """RSS/Atom via feedparser. Malformed feeds yield whatever entries are salvageable.
    `group_pattern` (source config `report_group_pattern`) is matched against the full
    description before it is cut to an excerpt."""
    parsed = feedparser.parse(content)
    items: list[NormalizedItem] = []
    for entry in parsed.entries:
        link = (entry.get("link") or "").strip()
        title_raw = entry.get("title") or ""
        title = sanitize_text(title_raw)[:500]
        if not link or not title:
            continue
        summary = entry.get("summary") or entry.get("description") or ""
        if not summary and entry.get("content"):
            try:
                summary = entry["content"][0].get("value", "")
            except (IndexError, KeyError, TypeError, AttributeError):
                summary = ""
        published = _struct_to_dt(
            entry.get("published_parsed") or entry.get("updated_parsed")
        )
        excerpt = make_excerpt(summary)
        metadata = {"feed_title": sanitize_text(parsed.feed.get("title", ""))}
        group = report_group(summary, group_pattern)
        if group is not None:
            metadata["report_group"] = group
        items.append(
            NormalizedItem(
                url=link,
                canonical_url=canonicalize_url(link),
                title=title,
                excerpt=excerpt,
                published_at=published,
                content_hash=content_hash(title, excerpt),
                raw_metadata=metadata,
            )
        )
    return items


def parse_json_api(data: object, mapping: dict, base_url: str) -> list[NormalizedItem]:
    """Generic JSON API parser driven by a per-source field mapping (from YAML):

    mapping:
      items_path: "results"          # dot path to the list
      url: "html_url"                # field names (dot paths) within each item
      title: "title"
      summary: "abstract"            # optional
      published: "publication_date"  # optional, ISO 8601
    """

    def dig(obj: object, path: str) -> object:
        cur = obj
        for part in path.split("."):
            if isinstance(cur, dict):
                cur = cur.get(part)
            else:
                return None
        return cur

    rows = dig(data, mapping.get("items_path", "")) if mapping.get("items_path") else data
    if not isinstance(rows, list):
        return []
    items: list[NormalizedItem] = []
    for row in rows:
        if not isinstance(row, dict):
            continue
        url = str(dig(row, mapping.get("url", "url")) or "").strip()
        title = sanitize_text(str(dig(row, mapping.get("title", "title")) or ""))[:500]
        if not url or not title:
            continue
        summary = dig(row, mapping["summary"]) if mapping.get("summary") else None
        published_raw = dig(row, mapping["published"]) if mapping.get("published") else None
        published = None
        if isinstance(published_raw, str):
            try:
                published = datetime.fromisoformat(published_raw.replace("Z", "+00:00"))
                if published.tzinfo is None:
                    published = published.replace(tzinfo=UTC)
            except ValueError:
                published = None
        excerpt = make_excerpt(str(summary)) if summary else None
        items.append(
            NormalizedItem(
                url=url,
                canonical_url=canonicalize_url(url),
                title=title,
                excerpt=excerpt,
                published_at=published,
                content_hash=content_hash(title, excerpt),
            )
        )
    return items


def page_text_hash(content: bytes) -> str:
    """Hash of normalized page text for page_watch sources (DEC-020)."""
    text = sanitize_text(content.decode("utf-8", errors="replace"))
    return hashlib.sha256(text.lower().encode()).hexdigest()


# Congress.gov API bill types → the bill's public page and its usual citation.
_CONGRESS_BILL_TYPES = {
    "HR": ("house-bill", "H.R."),
    "S": ("senate-bill", "S."),
    "HRES": ("house-resolution", "H.Res."),
    "SRES": ("senate-resolution", "S.Res."),
    "HJRES": ("house-joint-resolution", "H.J.Res."),
    "SJRES": ("senate-joint-resolution", "S.J.Res."),
    "HCONRES": ("house-concurrent-resolution", "H.Con.Res."),
    "SCONRES": ("senate-concurrent-resolution", "S.Con.Res."),
}


def _ordinal(n: int) -> str:
    suffix = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suffix}"


def _iso_date(value: object) -> datetime | None:
    if not isinstance(value, str):
        return None
    try:
        return datetime.fromisoformat(value[:10]).replace(tzinfo=UTC)
    except ValueError:
        return None


def parse_congress_bills(data: object) -> list[NormalizedItem]:
    """Bills from the Congress.gov API's `/v3/bill` list (DEC-035). Each links to the
    bill's congress.gov page (the API's own `url` field is the API address). The
    publication date is the latest action when the bill is first collected; a later
    action updates the excerpt and marks the item updated, but keeps that date."""
    rows = data.get("bills") if isinstance(data, dict) else None
    if not isinstance(rows, list):
        return []
    items: list[NormalizedItem] = []
    for row in rows:
        if not isinstance(row, dict):
            continue
        kind = _CONGRESS_BILL_TYPES.get(str(row.get("type") or "").upper())
        number = str(row.get("number") or "").strip()
        congress = row.get("congress")
        title = sanitize_text(str(row.get("title") or ""))
        if not kind or not number.isdigit() or not isinstance(congress, int) or not title:
            continue
        url = f"https://www.congress.gov/bill/{_ordinal(congress)}-congress/{kind[0]}/{number}"
        latest = row.get("latestAction")
        action: dict = latest if isinstance(latest, dict) else {}
        action_date = _iso_date(action.get("actionDate"))
        introduced = _iso_date(row.get("introducedDate"))
        parts = []
        if introduced:
            chamber = row.get("originChamber")
            where = f" in the {chamber}" if chamber in ("House", "Senate") else ""
            parts.append(f"Introduced {introduced.date().isoformat()}{where}.")
        if action.get("text"):
            when = f" ({action_date.date().isoformat()})" if action_date else ""
            parts.append(f"Latest action{when}: {action['text']}")
        excerpt = make_excerpt(" ".join(parts)) if parts else None
        full_title = f"{kind[1]} {number}: {title}"[:500]
        items.append(
            NormalizedItem(
                url=url,
                canonical_url=canonicalize_url(url),
                title=full_title,
                excerpt=excerpt,
                published_at=action_date or introduced,
                content_hash=content_hash(full_title, excerpt),
            )
        )
    return items
