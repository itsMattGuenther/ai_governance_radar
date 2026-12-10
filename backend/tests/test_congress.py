"""Congress.gov bills source (DEC-035): parsing, paging, the AI filter and the API key.
Fixtures are trimmed real responses from 2026-12-10, including H.R. 11301 (TRACE Act)."""

import json
from datetime import UTC, datetime

import httpx
from sqlalchemy import select

from app.ingestion import parsers, pipeline, safe_fetch
from app.ingestion.safe_fetch import FetchResult
from app.models import Item, Source
from app.services.classify import is_ai_relevant

API = "https://api.congress.gov/v3/bill?format=json&sort=updateDate+desc&limit=250"


def _page(feed_bytes, n: int) -> dict:
    return json.loads(feed_bytes(f"congress_bills_page{n}.json"))


def _source(db, **config) -> Source:
    src = Source(name="Congress.gov — bills", url="https://www.congress.gov/", feed_url=API,
                 source_type="congress_api", reliability_tier=1, category_default="regulation",
                 jurisdiction_code="US",
                 config={"require_ai_relevance": True, **config})
    db.add(src)
    db.commit()
    return src


def _fake_pages(pages: list[bytes], calls: list):
    def fake(url, **kwargs):
        calls.append((url, kwargs))
        return FetchResult(url=url, final_url=url, status_code=200, content=pages[len(calls) - 1])
    return fake


def test_parse_builds_public_links_and_titles(feed_bytes):
    items = parsers.parse_congress_bills(_page(feed_bytes, 1))
    trace = next(i for i in items if "11301" in i.title)
    assert trace.url == "https://www.congress.gov/bill/119th-congress/house-bill/11301"
    assert trace.title.startswith("H.R. 11301: To require covered platforms")
    assert trace.published_at == datetime(2026, 12, 9, tzinfo=UTC)
    assert trace.excerpt and "Introduced 2026-12-09 in the House." in trace.excerpt
    assert "Energy and Commerce" in trace.excerpt


def test_parse_skips_unknown_types_and_bad_shapes(feed_bytes):
    items = parsers.parse_congress_bills(_page(feed_bytes, 2))
    assert [i.url for i in items] == [
        "https://www.congress.gov/bill/119th-congress/senate-bill/389"]
    assert parsers.parse_congress_bills({"bills": "nope"}) == []
    assert parsers.parse_congress_bills([]) == []


def test_ordinals():
    assert [parsers._ordinal(n) for n in (1, 2, 3, 11, 12, 13, 21, 111, 119)] == [
        "1st", "2nd", "3rd", "11th", "12th", "13th", "21st", "111th", "119th"]


def test_ingest_pages_filters_and_keeps_key_out_of_urls(clean_db, feed_bytes, monkeypatch):
    db = clean_db
    src = _source(db)
    calls: list = []
    monkeypatch.setattr(pipeline.settings, "congress_api_key", "test-key-not-real")
    monkeypatch.setattr(pipeline, "safe_fetch", _fake_pages(
        [feed_bytes("congress_bills_page1.json"), feed_bytes("congress_bills_page2.json")], calls))
    run = pipeline.ingest_source(db, src)
    assert run.status == "success", run.error_message
    assert len(calls) == 2
    first_url, first_kwargs = calls[0]
    assert first_url.startswith(API + "&fromDateTime=")
    assert first_kwargs["extra_headers"] == {"X-Api-Key": "test-key-not-real"}
    assert all("test-key-not-real" not in url for url, _ in calls)
    assert calls[1][0].startswith("https://api.congress.gov/v3/bill?")

    titles = sorted(i.title for i in db.execute(select(Item)).scalars())
    # The farm bill and the battery bill are not about AI; the two AI bills are kept.
    assert len(titles) == 2
    assert titles[0].startswith("H.R. 11301:") and titles[1].startswith("H.R. 11312:")


def test_ingest_uses_demo_key_without_a_key(clean_db, feed_bytes, monkeypatch):
    db = clean_db
    src = _source(db)  # max_pages defaults to 8, but DEMO_KEY gets one page
    calls: list = []
    monkeypatch.setattr(pipeline.settings, "congress_api_key", "")
    monkeypatch.setattr(pipeline, "safe_fetch",
                        _fake_pages([feed_bytes("congress_bills_page1.json")], calls))
    assert pipeline.ingest_source(db, src).status == "success"
    assert len(calls) == 1
    assert calls[0][1]["extra_headers"] == {"X-Api-Key": "DEMO_KEY"}


def test_ingest_never_follows_a_next_link_off_the_api(clean_db, feed_bytes, monkeypatch):
    db = clean_db
    src = _source(db)
    page = _page(feed_bytes, 1)
    page["pagination"]["next"] = "https://evil.example/v3/bill?offset=3"
    calls: list = []
    monkeypatch.setattr(pipeline, "safe_fetch",
                        _fake_pages([json.dumps(page).encode()], calls))
    assert pipeline.ingest_source(db, src).status == "success"
    assert len(calls) == 1


def test_ingest_reads_from_last_success_with_overlap(clean_db, feed_bytes, monkeypatch):
    db = clean_db
    src = _source(db, max_pages=1)
    src.last_success_at = datetime(2026, 12, 10, 12, 0, tzinfo=UTC)
    db.commit()
    calls: list = []
    monkeypatch.setattr(pipeline, "safe_fetch",
                        _fake_pages([feed_bytes("congress_bills_page1.json")], calls))
    pipeline.ingest_source(db, src)
    assert calls[0][0].endswith("&fromDateTime=2026-12-10T10:00:00Z")


def test_rejects_a_feed_url_off_the_api(clean_db):
    db = clean_db
    src = _source(db)
    src.feed_url = "https://example.org/v3/bill"
    db.commit()
    run = pipeline.ingest_source(db, src)
    assert run.status == "error" and "api.congress.gov" in (run.error_message or "")


def test_super_intelligence_counts_as_ai():
    assert is_ai_relevant(
        "Policies on the Use of Generative Super Intelligence in Agency Adjudication", None)
    assert is_ai_relevant("Inaugurating the Era of Super Intelligence", None)
    assert is_ai_relevant("A superintelligence strategy", None)
    assert not is_ai_relevant("NIST redefines the SI base units", None)


def test_extra_headers_go_only_to_the_original_host(monkeypatch):
    seen: list[tuple[str, str | None]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append((request.url.host, request.headers.get("X-Api-Key")))
        if request.url.host == "api.congress.gov":
            return httpx.Response(302, headers={"location": "https://other.example/x"})
        return httpx.Response(200, content=b"{}")

    real_client = httpx.Client
    monkeypatch.setattr(safe_fetch.httpx, "Client",
                        lambda **kw: real_client(transport=httpx.MockTransport(handler), **kw))
    monkeypatch.setattr(safe_fetch, "_resolve_and_check", lambda host: "93.184.216.34")
    monkeypatch.setattr(safe_fetch._rate_limiter, "wait", lambda host: None)
    safe_fetch.safe_fetch("https://api.congress.gov/v3/bill", extra_headers={"X-Api-Key": "k"})
    assert seen == [("api.congress.gov", "k"), ("other.example", None)]


def test_a_later_action_updates_the_item_but_keeps_its_date(clean_db, feed_bytes, monkeypatch):
    db = clean_db
    src = _source(db, max_pages=1)
    page = _page(feed_bytes, 1)
    calls: list = []
    monkeypatch.setattr(pipeline, "safe_fetch", _fake_pages([json.dumps(page).encode()], calls))
    pipeline.ingest_source(db, src)
    trace = next(b for b in page["bills"] if b["number"] == "11301")
    trace["latestAction"] = {"actionDate": "2026-12-15", "text": "Ordered to be reported."}
    calls.clear()
    monkeypatch.setattr(pipeline, "safe_fetch", _fake_pages([json.dumps(page).encode()], calls))
    pipeline.ingest_source(db, src)
    item = db.execute(select(Item).where(Item.title.startswith("H.R. 11301"))).scalar_one()
    assert item.change_type == "update"
    assert "Ordered to be reported." in (item.excerpt or "")
    assert item.published_at.date().isoformat() == "2026-12-09"


def test_a_failing_later_page_keeps_the_earlier_ones(clean_db, feed_bytes, monkeypatch):
    db = clean_db
    src = _source(db)
    monkeypatch.setattr(pipeline.settings, "congress_api_key", "test-key-not-real")
    pages = [feed_bytes("congress_bills_page1.json")]

    def fake(url, **kwargs):
        if pages:
            return FetchResult(url=url, final_url=url, status_code=200, content=pages.pop())
        raise pipeline.FetchError("HTTP 429 from https://api.congress.gov/v3/bill")

    monkeypatch.setattr(pipeline, "safe_fetch", fake)
    run = pipeline.ingest_source(db, src)
    assert run.status == "error"
    assert len(db.execute(select(Item)).scalars().all()) == 2


def test_reread_repair_moves_last_success_back_once(clean_db):
    from app.services.repairs import CONGRESS_REREAD_FROM, apply_repairs

    db = clean_db
    ran = _source(db)
    ran.last_success_at = datetime(2026, 12, 10, 18, 30)
    never = Source(name="Never run", url="https://www.congress.gov/", feed_url=API,
                   source_type="congress_api", reliability_tier=1)
    db.add(never)
    db.commit()
    assert apply_repairs(db)["congress-reread-from-2026-12-09"] == 1
    db.refresh(ran)
    db.refresh(never)
    assert ran.last_success_at.replace(tzinfo=UTC) == CONGRESS_REREAD_FROM
    assert never.last_success_at is None
    assert "congress-reread-from-2026-12-09" not in apply_repairs(db)
