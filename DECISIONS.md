# Decisions

Architecture/product decision records. Format: decision · alternatives · rationale ·
consequences. §NN references the original spec document.

---

## DEC-001 — SQLite is the default database; schema stays Postgres-compatible
> **Superseded in part by DEC-019** (2026-08-11 architecture review): SQLite is now the
> *only supported* database in V1; the tested-Postgres-compatibility promise is dropped.

**Decision:** Ship V1 on SQLite (WAL mode) as the default and only required database.
Write all SQLAlchemy models and Alembic migrations dialect-portably so PostgreSQL is a
config-swap (`DATABASE_URL`) for hosted/team instances.
**Alternatives:** (a) Postgres as default per spec §30 "prefer PostgreSQL as canonical";
(b) Postgres-only with a bundled container.
**Rationale:** Local-first is the canonical deployment (§45) and the spec explicitly
permits SQLite locally. A DB server adds a container, ops burden, and a hard Docker
dependency for what is a single-user desktop-class workload. SQLite + FTS5 covers V1
search too. This inverts the spec's *default* but honors its *requirement* (Postgres
compatibility) via portable schema.
**Consequences:** Zero-install local run (`pip install` + one command). Must avoid
dialect-specific features (arrays, tsvector) or hide them behind service interfaces
(SearchService). CI should eventually run tests against Postgres to keep the claim honest.

## DEC-002 — Flat `backend/` + `frontend/` layout instead of apps/packages monorepo
**Decision:** Two top-level projects plus `data/`, `docs/`. No `packages/ui|types|config`.
**Alternatives:** spec §88 monorepo (apps/web, apps/api, packages/*) with a workspace tool.
**Rationale:** §88 itself allows a "materially simpler architecture". One frontend and one
backend don't need workspace tooling; shared types come from the OpenAPI contract. Fewer
moving parts for contributors and for one maintainer.
**Consequences:** If a second app (MCP server, CLI client) appears in Phase 3/4, revisit.

## DEC-003 — Keep the spec's Python/FastAPI backend (two-language repo accepted)
**Decision:** Python 3.12 + FastAPI + SQLAlchemy for the API and ingestion.
**Alternatives:** single-language TypeScript stack (Node + Fastify/Hono + Drizzle) to
avoid two toolchains.
**Rationale:** Ingestion is the hard part of this product, and Python's feed/scraping
ecosystem (feedparser, httpx, bleach) is the most mature and boring option; FastAPI gives
typed models + free OpenAPI docs (§54 documented API). The spec recommends it and no
material simplification justified overriding it.
**Consequences:** Contributors need Python and Node. Mitigated by one-command dev scripts
and Docker.

## DEC-004 — Vite SPA, no Next.js/SSR
**Decision:** React + Vite single-page app.
**Alternatives:** Next.js (spec allows if SSR materially helps).
**Rationale:** Local-first single-user dashboard: no SEO, no first-paint-critical public
pages. SSR adds a server runtime and framework coupling for zero product value here. Also
keeps a future static Netlify deploy of the frontend trivial (§46).
**Consequences:** None significant for V1.

## DEC-005 — Search via SQLite FTS5 behind a SearchService interface
**Decision:** FTS5 virtual table for §28 search; grouped results done in the API layer.
**Alternatives:** Meilisearch/Typesense container; Postgres tsvector; LIKE queries.
**Rationale:** No extra service, adequate quality for tens of thousands of items,
satisfies "searchable" acceptance criteria. Interface seam allows tsvector on Postgres.
**Consequences:** No typo tolerance/semantic search in V1 (semantic search is Phase 2
via embeddings anyway).

## DEC-006 — Regulatory heat map as SVG choropleth, not MapLibre GL
> **Amended by DEC-022**: implement with d3-geo + topojson-client directly (no
> react-simple-maps), Natural Earth data vendored in the repo.

**Decision:** Implement §21's world map with react-simple-maps (or hand-rolled SVG) over
Natural Earth TopoJSON, colored by a clearly-labeled activity metric.
**Alternatives:** MapLibre GL JS per spec recommendation.
**Rationale:** All §21 requirements (country status, hover, click, filters, legend) are
country-level — WebGL tiles buy nothing but ~250KB+ of dependency, GPU variance, and
complexity. "Few dependencies / simplicity" wins; the spec's mapping tech is a
recommendation, not a requirement.
**Consequences:** No zoom-to-street detail (not needed). MapLibre remains the upgrade
path if sub-national mapping (US states) outgrows SVG — unlikely.

## DEC-007 — V1 ships with zero LLM code paths
**Decision:** No provider abstraction, no LLM calls, no embeddings in V1. Deterministic
rule-based classification, dedupe, scoring, and Morning Brief only. Settings shows the
AI section as "available in a future release".
**Alternatives:** building the LLMProvider interface now.
**Rationale:** §33 mandates V1 works without an LLM; building unused abstraction ahead
of need is speculative complexity. Architecture keeps a clean seam (services take
interfaces; prompt-injection data boundary already respected in design).
**Consequences:** Phase 2 adds `providers/` fresh; some scoring heuristics may later be
replaced/augmented by model output with an evaluator (§41–42).

## DEC-008 — Single-user, no auth, no `users` table in V1
**Decision:** Single local user; preferences in `app_state`; watchlist is one implicit
list (`watches` table). API binds to localhost by default.
**Alternatives:** users/sessions/auth now.
**Rationale:** §74 acceptance criteria contain no multi-user requirement; local-first
single-professional is the primary persona (§3). Auth is the classic V1 scope-killer.
**Consequences:** A hosted multi-tenant instance needs auth work later; `watches` and
`app_state` would gain a `user_id`. Documented limitation in README/SECURITY notes:
don't expose the API publicly.

## DEC-009 — Ingestion = one-shot CLI + optional in-process scheduler
> **Amended by DEC-016**: the in-process scheduler is a plain asyncio loop, not APScheduler.

**Decision:** `radar ingest` CLI is the canonical trigger; APScheduler runs it on
interval inside the API process when `SCHEDULER_ENABLED=true`. No queue, no worker
containers.
**Alternatives:** Celery/RQ + Redis; separate worker container; cron-only.
**Rationale:** §30 says "do not build a complex distributed task queue for V1". Polling
a few dozen feeds every 6h is trivial concurrency.
**Consequences:** Long fetches share the API process (acceptable; httpx async +
timeouts). Cron/GitHub Actions can drive the CLI without the scheduler.

## DEC-010 — V1 scope = Phase 0/1/1.5 build lists judged by §74 acceptance criteria
**Decision:** Dedicated Rankings (§12), Training/Certifications (§13), and
Events/Conferences (§14) **pages** are deferred. Their content types exist as item
categories so ingestion/search/KPI ("New Opportunities" counts training/event items)
still work. Morning Brief ships in V1 as a deterministic view (see DEC-013).
**Alternatives:** building all nine domain pages in V1.
**Rationale:** The spec is internally ambiguous: §6 lists nine domains "V1 should
contain", but §66 Phase 1 builds only dashboard/regulatory/standards/incidents/watchlist/
search, and §74 (explicitly "V1 is complete only when") requires only those. §93 resolves
conflicts: small excellent V1, feature breadth last.
**Consequences:** Sidebar shows deferred sections as future/hidden. Backlog contains the
deferred pages as post-V1 tasks.

## DEC-011 — Tracked normalized PRODUCT_SPEC.md; original spec file left gitignored
**Decision:** `PRODUCT_SPEC.md` (normalized, §-referenced) is the authoritative tracked
spec. The original `AI_Governance_Radar_Product_Design_Development_Spec.md` remains in
the working tree and remains listed in `.gitignore` (a pre-existing user choice this
session preserved).
**Alternatives:** committing the original verbatim; deleting it.
**Rationale:** The task required normalization without material requirement changes;
the original's ignore entry predates this session and was not overridden without owner
input. All normalization deltas are these DEC records.
**Consequences:** Fresh clones only get the normalized spec. **Recommend the owner
either commits the original (remove the .gitignore line) or confirms the normalized
spec as sole source of truth.**

## DEC-012 — Alembic migrations from day one
> **Superseded by DEC-021** (2026-08-11 architecture review): migrations begin at the
> first tagged release, not day one.

**Decision:** All schema changes flow through Alembic, starting with the initial schema.
**Alternatives:** `create_all()` now, migrations later.
**Rationale:** Long-running multi-session project with a persistent local DB; retrofitting
migrations after users have data is far costlier than starting clean.
**Consequences:** Slightly slower first schema task; every model change needs a revision.

## DEC-013 — Morning Brief is V1, deterministic-only
> **Superseded by DEC-028** — the brief proved to be a subset of the dashboard and
> was removed.

**Decision:** Ship `/brief` in V1: pure aggregation over stored data (high-impact since
last visit, per-domain counts, watchlist deltas) per §25's layout. No LLM narrative.
**Alternatives:** defer entirely to Phase 3 (where §66 lists "morning brief").
**Rationale:** Spec conflict — §25 calls it "one of the most important features" and
says "generated deterministically from stored data first", while §66 puts it in Phase 3.
Read §66's Phase 3 entry as the *automated/LLM* brief. The deterministic version is a
cheap query + template over data V1 already has, and it directly serves the core product
question ("what happened since I last looked?").
**Consequences:** Small extra V1 surface; Phase 3 upgrades it rather than creating it.

## DEC-014 — Regulations/standards/incidents are curated records; ingestion only flags
**Decision:** Structured legal/lifecycle/incident fields are written only via reviewed
seed data or explicit API edits. The pipeline links evidence items and can mark an entity
"needs review", but never mutates status/dates/penalties itself.
**Alternatives:** auto-updating status from feed text (regex/LLM).
**Rationale:** §7 "never represent legal status solely based on an LLM summary", §65
structured fields require evidence, §93 correctness + source integrity first. Without an
LLM, auto-extraction of legal status would be guesswork.
**Consequences:** V1 regulatory status freshness depends on curation; the "needs review"
queue makes that workable for one maintainer. Phase 2/3 agents can draft updates for
human review.

## DEC-015 — Excerpt-only storage; no full-article republication
**Decision:** Store title, metadata, and a sanitized plain-text excerpt (≤ ~500 chars)
plus the original URL; never full copyrighted article bodies.
**Alternatives:** full-text archival.
**Rationale:** §61 copyright/attribution rules; keeps DB small; the product is a radar,
not an archive. (Full text of *public-domain government documents* may be revisited for
diffing in Phase 2's "what changed" document diffs.)
**Consequences:** V1 change detection is hash/metadata-based, not section-level diffs;
§27's rich diffing is deferred with this.

---

*DEC-016 through DEC-022 result from the 2026-08-11 skeptical architecture review,
optimizing for a small open-source team maintaining the project for years.*

## DEC-016 — Plain asyncio loop instead of APScheduler (amends DEC-009)
**Decision:** The optional in-process scheduler is a single asyncio background task in
the FastAPI lifespan: every N minutes, run ingestion for sources whose interval has
elapsed. ~20 lines, zero dependencies.
**Alternatives:** APScheduler (previous plan); cron-only.
**Rationale:** APScheduler brings cron expressions, job stores, executors, and misfire
handling — none needed for "poll a few dozen feeds when due". One less dependency to
track for years; behavior trivially unit-testable.
**Consequences:** No cron-syntax schedules (per-source interval minutes only — which is
all the spec asks for). `SCHEDULER_ENABLED` env flag unchanged.

## DEC-017 — Single-process deployment: the API serves the built frontend
**Decision:** `vite build` output is served by FastAPI as static files. Canonical local
run = one process, one port (`radar serve` → http://localhost:8000). Docker becomes ONE
image (optional convenience via a minimal docker-compose.yml), not two images + nginx,
and is **not** the canonical path.
**Alternatives:** (a) previous plan: frontend container (nginx) + backend container,
compose canonical per §45; (b) Electron/desktop wrapper.
**Rationale:** For a single-user local-first app, Docker Desktop (WSL2, licensing,
resources) is a heavier prerequisite than Python — spec §45's `docker compose up` is a
means to "start locally with one command", not an end. One process removes CORS config,
the nginx image, the port-3000/8000 split, and halves the deployment surface a small
team must keep working for years. Dev mode keeps Vite's dev server + proxy for HMR.
**Consequences:** docker-compose.yml still ships (spec checkbox §74 "Docker deployment
works") but wraps the single image. A future public demo can still host the SPA
statically (DEC-004 preserved this). README documents both paths, simplest first.

## DEC-018 — Data model trim: drop `tags`/`item_tags` and the `jurisdictions` table
**Decision:** V1 schema is 12 tables (+ FTS index): sources, source_runs, items,
item_clusters, entities, regulations, standards, incidents, entity_events,
item_entities, watches, app_state. Tagging is covered by the existing `categories` JSON
list on items; jurisdictions become a static Python module (code, name, kind, parent,
iso3) shipped with the app.
**Alternatives:** keep all 15 tables (previous plan).
**Rationale:** Tags duplicated categories with no V1 feature behind the difference.
Jurisdictions are a slow-changing reference list — a constants module is versioned with
code, needs no migration, and the map/filters read it directly. Fewer tables = fewer
migrations, fixtures, and API surfaces to maintain.
**Consequences:** Watch-by-tag becomes watch-by-category (same UX). If user-defined
tags become a real feature later, add the tables then. Jurisdiction validation happens
in code, not FK constraints (acceptable: values originate from the same module).

## DEC-019 — SQLite is the *only* supported database in V1 (supersedes part of DEC-001)
**Decision:** V1 supports SQLite, period. No `DATABASE_URL` Postgres path, no dual-
dialect CI, no SearchService abstraction over FTS5 — search code targets FTS5 directly
in one module. We avoid gratuitous SQLite-isms elsewhere (SQLAlchemy keeps the door
ajar), but compatibility is not promised, tested, or documented.
**Alternatives:** previous plan — untested "Postgres-compatible" claim with a swap
interface; dual-dialect CI.
**Rationale:** An untested compatibility promise is technical debt pretending to be a
feature: it constrains every schema/search decision and *will* silently rot. No V1
deployment needs Postgres (single user, tens of thousands of rows). When a hosted
multi-tenant instance is genuinely planned, migrate deliberately with real tests.
**Consequences:** One database to document, back up (copy one file), and debug. Search
is simpler. A future Postgres port is a real project — accepted and recorded.

## DEC-020 — V1 ingests feeds/APIs only; feed-less pages get hash-based change monitoring
**Decision:** V1 parsers: RSS, Atom, JSON APIs. No structured HTML scraping. Tier-1
sources without feeds (ISO pages, some state legislatures) are covered by a
**page-watch** source type: fetch → normalize text → hash → on change, emit a
"page changed — review" item/entity_event linking the URL. A human curates the actual
facts (consistent with DEC-014).
**Alternatives:** per-site HTML scrapers (previous plan allowed `html` parsing).
**Rationale:** Every bespoke scraper is a permanent maintenance liability that breaks
silently on redesigns — the worst possible burden for a small team over years. Hash
monitoring delivers the product's core promise ("detect that something changed") at
~zero marginal maintenance, and the curated-record model already requires human review
for structured facts anyway.
**Consequences:** Feed-less sources yield "something changed here" signals, not parsed
items — a deliberate fidelity trade. The `html` source_type becomes `page_watch`.
Community scrapers can arrive post-V1 as isolated, fixture-tested plugins if ever.

## DEC-021 — Alembic starts at schema freeze / first release (supersedes DEC-012)
**Decision:** During pre-release development, the schema is created via
`metadata.create_all()`; breaking model changes are handled by "delete radar.db and
re-seed" (documented). The initial Alembic migration is generated once, from the final
models, when V1 tags. All post-release changes flow through Alembic.
**Alternatives:** Alembic from day one (previous plan).
**Rationale:** Pre-release there are no users and all data is reproducible (seed +
re-ingest), so migrations protect nothing while taxing every model iteration with
revision churn. Generating migration #1 at freeze costs nothing — the "painful
retrofit" DEC-012 feared only exists once real users hold data.
**Consequences:** Contributors occasionally reset their local DB before v0.1 —
acceptable and documented. Watchlists made during development are disposable.

## DEC-022 — Map built on d3-geo + topojson-client directly (amends DEC-006)
**Decision:** Render the choropleth with `topojson-client` + `d3-geo` (geoPath /
geoNaturalEarth1) in a React SVG component (~50–80 lines). Natural Earth countries
TopoJSON is **vendored in the repo** — no runtime download, preserving offline/local-
only operation.
**Alternatives:** react-simple-maps (previous plan) — a wrapper over these same libs
with sporadic maintenance history.
**Rationale:** Removing a semi-maintained wrapper dependency in favor of its two small,
stable, widely-used foundations is strictly less risk over a multi-year horizon, and
the wrapper saved little code.
**Consequences:** We own ~80 lines of projection/path code (fixture-testable). Data
attribution note for Natural Earth (public domain) in README.

---

*DEC-023+ recorded during V1 implementation (2026-08-11).*

## DEC-023 — Hand-rolled UI primitives instead of shadcn/ui
**Decision:** Implement the DESIGN_SYSTEM.md components (badges, pills, cards, states,
drawer, watch button) directly in Tailwind + React; no shadcn/ui, no Radix.
**Alternatives:** shadcn/ui per original plan.
**Rationale:** Every component in the design system is bespoke intelligence-terminal
UI, not a generic admin control; shadcn's value (prebuilt generic components) didn't
apply, and the copied-in code would have been restyled beyond recognition anyway.
Fewer dependencies, less code to own.
**Consequences:** Complex controls (combobox, popover menus) would need Radix later if
ever required. Current UI needs none.

## DEC-024 — Brief window has a 24-hour floor; watch deltas reset on leaving Watchlist
**Decision:** (a) The Morning Brief covers `min(last_visit, now − 24h)` — at least a
full day, more if the user was away longer. (b) `POST /visit` (app load) only updates
the app-level timestamp; per-watch `last_viewed_at` resets when the user leaves the
Watchlist page, via `POST /watchlist/mark-viewed`.
**Alternatives:** naive "since last visit" everywhere (original implementation).
**Rationale:** Found via real browser QA: marking everything visited on app load made
the Brief and watch deltas almost always empty — the app reported "nothing happened"
seconds after showing what happened. "What changed since I last looked?" (§25/§51)
means since the user *reviewed* the information, not since the process started.
**Consequences:** Brief always has a day of content; watchlist statuses persist until
actually viewed; frequent visitors see stable, truthful deltas.

## DEC-035 — Bills in Congress from the Congress.gov API; "Super Intelligence" counts as AI; hourly rebuilds
**Decision:** (a) A `congress_api` source reads the Congress.gov API's bill list
(`/v3/bill`, sorted by update) for bills updated since the last success, less two
hours, up to 8 pages of 250, and keeps those whose title or latest action is about AI.
Items link to the bill's congress.gov page and are dated by the latest action when
first collected; a later action updates the excerpt and marks the item updated, but
does not move its date. The key is a free api.data.gov key, read from
`CONGRESS_API_KEY` and sent as an `X-Api-Key` header that SafeFetcher gives only to the
original host; with no key the shared `DEMO_KEY` is used, one page per run. (b) The AI filter matches
"super intelligence", and the Federal Register query searches it alongside "artificial
intelligence": since EO 14434 (signed 2026-09-29) federal documents use that term.
Bare "SI" does not count (NIST uses it for the units system). (c) The publish workflow
runs hourly instead of every 6 hours (changes DEC-029's cadence); each source still
polls on its own interval.
**Alternatives:** (a) GovInfo's keyless bills RSS: it lists every printed bill, covers
about a day, and bill text is printed days after introduction (H.R. 11301 had no text
on 2026-12-10). Policy-news RSS feeds: of nine that loaded on 2026-12-10, none carried
the TRACE Act. The Congress.gov website refuses automated readers. (c) An external
trigger (a Cloudflare cron calling `workflow_dispatch`): reliable, but needs a GitHub
token stored at Cloudflare.
**Rationale:** The owner was asked about the TRACE Act (H.R. 11301) the day after it
was introduced, and the site had nothing. Replayed on 2026-12-10, the API listed the
bill with an official title that passes the AI filter, plus four other AI bills from
the same day. The key is free, and the site still works without it (DEMO_KEY, or the
source failing visibly on Source Health), so the zero-paid-keys rule holds. At "every 6
hours" GitHub ran the workflow every 11–18 hours from 5 to 10 December 2026.
**Consequences:** Federal bills appear on Home under "From government sources" within
about two hours of Congress.gov listing them, usually the day after introduction; they
are feed items, and a bill becomes a curated record only by hand (DEC-014). The filter
reads the bill's display title, which for about a quarter of new bills (24 of 88
introduced 7–9 Dec 2026) is already a short title such as "Tax Refund Protection
Act"; an AI bill named without AI words is missed until its latest action mentions
AI (T-052). State bills are still not collected. On GitHub's shared runners DEMO_KEY can run out, so the
repository needs a `CONGRESS_API_KEY` secret. About 24 runs a day, each about a minute
on a public repository.

## DEC-034 — Old databases upgrade through new tables and one-time repairs, not migrations
**Decision:** Schema additions are new tables, which `create_all()` adds to an
existing database; no column is added to an existing table. Fixes to how stored rows
were written run once per database as named repairs (`services/repairs.py`), recorded
under `repairs_applied` in `app_state` and run by `seed_all` after the source registry
is re-read. The first two decode HTML entities left in stored titles and excerpts and
group stored incident reports by their source's incident number (T-042).
**Alternatives:** adopt Alembic now (DEC-021 planned it at V1 but it was never set up);
`ALTER TABLE` statements at startup; ask the owner to delete and re-seed.
**Rationale:** The public site's database persists between runs (DEC-029), so "delete
radar.db and re-seed" would discard every collected item, and the publish workflow
must upgrade it without a manual step. New tables need no migration tool. A repair
that runs once and is recorded can't be applied twice, and running it from
`seed_all` lets it read current source configuration.
**Consequences:** A change that truly needs a new column on an existing table still
means adopting Alembic first. Repairs stay in the code for databases that have not had
them; a repaired row whose excerpt may now be cut at a different point is flagged
`refresh_text`, so the next collection takes the feed's text without reporting an
update.

## DEC-033 — "Watch Board": home leads with dates and record changes; visual system revised (supersedes DEC-025)
**Decision:** (1) Home becomes a watch board built on the curated records: tiles for
the nearest dates, then Dates ahead, Record changes, Laws by stage and a feed panel
limited to government sources. The counter row, Top Developments, the map, Standards
Watch, Regulatory Pulse and the "Latest" strip leave Home; the map moves to the Laws
page. (2) Laws carry curated **milestones** (dated phases and deadlines) and an
optional `superseded_by` link. Every list of upcoming dates reads milestones only.
(3) The visual system changes to "Watch Board" (DESIGN_SYSTEM.md): flat fills, 6px and
4px corners, separate panels with shaded headers, one coloured chip per row, real
dates and day counts, a status strip, a notice banner and top tabs in place of the
side rail. Impact rings and confidence dots leave list rows. (4) Source Health folds
into a new About page. (5) The static export also writes a calendar file of
milestones ahead and a feed of record changes; this un-parks that one slice of
"reports/exports".
**Alternatives:** keep DEC-025's "alive" system and only fix defects; a fully flat
console with hairlines, uppercase mono labels and no chips (mocked first and rejected
by the owner as hard to skim and short on character).
**Rationale:** A review of the public site on 2026-11-25 found that four of Home's
seven modules were driven by the automated feed (55 items that week, 3 from a
government source) while the 23 checked records sat below the fold. The nearest legal
date existed only in a record's notes text. The impact score never reads content
(78 of 163 items scored exactly 42), so it cannot rank a home page. The owner judged
the DEC-025 look to be generic SaaS with too much spacing, asked for the feel of
defence and operations software, and chose the version that keeps colour and panel
separation.
**Consequences:** New curated data to maintain: milestones are legal dates and follow
DEC-014 and DEC-031 like any other structured field. `flag-icons` and
`us-state-flags` stay; the fonts change to IBM Plex Sans and Mono. This is not the
Morning Brief or the Watchlist returning (DEC-028 stands): no new page duplicates the
dashboard, and nothing is per-user.

## DEC-032 — Public site served from Cloudflare at aigov.mattguenther.com (supersedes DEC-029's hosting)
**Decision:** The static public site (DEC-029, unchanged in every other respect) is
deployed by `wrangler deploy` as an assets-only Cloudflare Worker (`wrangler.jsonc`)
on the custom domain `aigov.mattguenther.com`, replacing GitHub Pages. Unknown paths
return `index.html` with HTTP 200 (`not_found_handling: single-page-application`).
`frontend/public/_headers` sets a strict Content-Security-Policy and other security
headers, a year-long cache for hashed assets and a 5-minute cache for `data/*.json`.
GitHub Actions still collects, saves the database to `radar-data` and builds; only the
last step changed. CI authenticates with the `CLOUDFLARE_API_TOKEN` and
`CLOUDFLARE_ACCOUNT_ID` repository secrets.
**Alternatives:** GitHub Pages (free and in one place, but deep links returned 404
and no response headers could be set); Cloudflare Pages (in maintenance in favour of
Workers static assets); Netlify (every production deploy draws on a shared credit
pool, and four deploys a day would exhaust it).
**Rationale:** The owner already pays for the Cloudflare plan, the mattguenther.com
DNS zone is on Cloudflare, and static-asset requests and deploys cost nothing. Deep
links returning 200 make detail pages shareable. Security headers matter because the
site displays text from outside feeds.
**Consequences:** A fork must change the `routes` pattern or use `workers.dev`.
Deploys depend on a Cloudflare API token; if it expires, collection and the database
snapshot still succeed and only the deploy step fails. The old base-path option
(`SITE_BASE_PATH`) is gone because the site lives at a domain root.

## DEC-031 — Displayed regulation confidence ages with its verification
**Decision:** The API and static export report a regulation's `confidence` as the
curated value, lowered one level (never below `low`) for each of: (a) the effective
date or compliance deadline has passed since `last_verified_at`; (b) the record was
last verified more than 90 days ago (`REVERIFY_DAYS`, the same threshold as the UI's
"may be stale" warning). The curated value is kept as `curated_confidence`, and
`confidence_notes` says why it was lowered; the regulation table's badge tooltip and
the detail page show the reasons. Rule: `regulation_confidence()` in
`services/scoring.py`.
**Alternatives:** a UI-only warning (already existed and was not enough); a separate
`effective_confidence` field (readers and future agents would pick the wrong one).
**Rationale:** The skeptic review of 2026-10-29 found Colorado shown as "Signed,
effective Jun 30, 2026, Conf High" four months after that date passed, while the law
had reportedly been replaced, and the EU AI Act still showing the Aug 2, 2026
high-risk deadline. A record nobody has re-checked must not keep claiming high
confidence, and anything that reads `confidence`, people or agents, should get the
conservative value by default. Derived at read time, so it never writes curated data
(DEC-014).
**Consequences:** Re-verifying a record means updating `last_verified_at` in
`data/seed/entities.json`. Every record needs a check at least every 90 days to keep
its curated confidence.

## DEC-030 — Dashboard windows use publication date; page-change alerts never rank
**Decision:** (a) Time windows ("last 7 days") filter on publication date, falling
back to collection time only when a feed omits one (`EVENT_TIME` in
`services/item_query.py`), for KPIs, the `since`/`until` item filters, and the map's
recent-activity counts. (b) Page-watch "page changed" signals are excluded from Top
Developments and the High-impact KPI, and every KPI counts distinct developments
(clusters collapsed). (c) Each KPI links to an All Sources view with the same window
and filters, so the number on the card equals the list behind it. (d) Top
Developments covers the last 30 days of real items; demo data appears there only as a
first-run fallback when nothing real qualifies.
**Alternatives:** keep collection-time windows; lower page_watch impact scores in
`scoring.py` instead of filtering.
**Rationale:** Found on 2026-09-29 after the app sat idle for seven weeks: one ingest
made "195 changes, last 7 days" when 127 of those were published weeks earlier, and
"100 incident reports" counted a backlog. Top Developments ranked all-time, so a DEMO
item (77) and two content-free "Page changed" alerts held the top three slots
indefinitely. Only five items had ever scored ≥70, and three of them were those.
Page-change scores reflect the source's tier, not the change, so ranking them misleads.
Filtering keeps scoring transparent and unchanged (DEC-014 factors still shown).
**Consequences:** KPIs are lower and truthful; "High impact" is often 0 because real
items rarely reach 70, which is a scoring-calibration question left open. Page-change
alerts stay visible in the feed and All Sources, with a toggle to hide them.

## DEC-029 — Public site = static snapshot on GitHub Pages, rebuilt every 6 hours
**Decision:** The public instance is a static build of the SPA (`npm run
build:static`) plus a JSON snapshot (`radar export-static`), rebuilt and deployed to
GitHub Pages by `.github/workflows/publish.yml` every 6 hours and on pushes to main.
The SQLite database persists between runs on the `radar-data` branch as a single
force-pushed commit. Static mode hides every write surface (ingest, source edits,
import/export, demo toggle), and Settings becomes a read-only Source Health page.
Demo data is never published (`DEMO_DATA=false`; the exporter also filters
`is_demo`). This un-parks the post-V1 "Netlify demo instance" (§46–47) at the owner's
request, using a different mechanism.
**Alternatives:** host the live FastAPI app (Fly.io, Render, or a VPS) behind a new
read-only mode; static SPA on Netlify plus a separate read-only API (ARCHITECTURE.md
§8); local-only distribution.
**Rationale:** The owner's goal is a public resource that needs almost no
maintenance. V1 has no auth (DEC-008), so the live API cannot be exposed without a
read-only mode, and a server needs patching, uptime, and money. Data only changes when
ingestion runs, so a periodic snapshot loses nothing: no server, no cost, no attack
surface, and it scales to any traffic. GitHub Pages keeps everything in one repo.
Client-side filters and search mirror the API; verified identical on 7 filter
combinations and 5 search queries against the live app.
**Consequences:** `items.json` holds the 3,000 most recent items (`ITEM_CAP`); older
items stay in the database. Search uses token-prefix matching instead of FTS5 bm25, so
it returns the same results in a different order. Deep links to detail pages are served
by `404.html` (they work for people, but link unfurlers and crawlers see HTTP 404);
top-level pages get `.html` shells and return 200. GitHub disables scheduled workflows
on public repos after 60 days without repository activity. The per-run push to
`radar-data` should count as activity (unverified); if the schedule is ever disabled,
re-enable it in the Actions tab. Curated records (DEC-014) still need human
re-verification, which automation cannot do. The local app is unchanged.

## DEC-028 — Morning Brief and Watchlist removed; feed renamed "All Sources"
**Decision:** Remove the Morning Brief page and `/api/brief`, remove the Watchlist
entirely (page, `watches` table, `changes.py`, `/api/watchlist*`, watch buttons,
sidebar badge, export payload, and the `watched_match` scoring factor), drop the
"since your last visit" machinery (`/api/visit`, `last_visit_at`), and rename
"Intelligence Feed" to **All Sources**. `brief.py` becomes `summary.py`, retaining
only `dashboard_summary`. Supersedes DEC-013 (Morning Brief in V1) and the watchlist
half of DEC-008.
**Alternatives:** keep both; keep the brief as a dashboard time-window control; keep
the watchlist for future scale.
**Rationale:** Owner assessment, and the data agreed. The brief showed 3 high-impact
items and category counts — a strict subset of the dashboard, which shows the same
items plus map, regulatory pulse, standards, incidents, and source health. The
dashboard *is* the brief in this product. The watchlist is a scale feature: with 22
tracked entities and 10 regulations the entire corpus fits on one screen, so watching
a subset adds ceremony without reducing anything. "Intelligence Feed" also misnamed
the firehose as though it were the important surface, when its job is search and
filter across everything collected.
**Consequences:** Six surfaces remain, each with a distinct job: Home (what matters
now), Regulatory Radar and Standards (curated reference), Incidents & Risks (curated
analysis plus the incident stream), All Sources (everything, filterable), Settings.
Deviates from spec §25 (Morning Brief) and §5.5/§51 (Watchlists) — recorded in
PRODUCT_SPEC.md. When coverage grows enough to need filtering, the better successor
is §80's personal intelligence layer (my jurisdictions / my frameworks), which
filters the whole product, rather than manual starring. Both features are recoverable
from git history.

## DEC-027 — Events & Training removed from the product (supersedes DEC-026)
**Decision:** Remove the Events & Training page, the "New Opportunities" KPI, the
`sitemap_events` source type and its schema.org Event parser, the Relve and NIST
Events sources, and the `event`/`training` classification rules. The dashboard's
fourth KPI becomes **Sources reporting** (healthy/enabled), linking to Settings.
The `event`/`training` category *values* remain valid in the data model in case a
dedicated source is ever added.
**Alternatives:** keep the working Relve-backed calendar (DEC-026); curate events
manually; keep the page with an honest empty state.
**Rationale:** Owner decision after seeing the working implementation. Even with real
structured data, the available catalogue was general AI/developer/security
conferences rather than AI governance events, and training/certifications had no
source at all. A feature that cannot be made reliably relevant is worth less than the
maintenance and attention it costs — "signal over volume" (§77) applied to features,
not just items. The replacement KPI is always backed by real data and answers whether
the other three numbers can be trusted.
**Consequences:** Deviates from spec §13/§14 (Training, Events domains) and §19's
"New Opportunities" KPI; PRODUCT_SPEC.md records the deviation. 28 collected event
items and their two sources were deleted. Restoring the feature means reverting this
commit — the parser was well-tested and is in git history.

## DEC-026 — Structured-data (schema.org) ingestion is allowed; HTML scraping is not
> **Superseded by DEC-027** — the events feature it enabled was removed, and the
> `sitemap_events` parser with it. Retained because the reasoning still applies if
> structured-data ingestion is ever revisited: JSON-LD parsing is standards-based and
> fails cleanly, unlike the bespoke HTML scrapers DEC-020 rules out.
**Decision:** Add a `sitemap_events` source type that reads a sitemap, fetches the
listed pages, and extracts **schema.org JSON-LD** (`@type: Event`). Only pages not
already stored are fetched, capped per run.
**Alternatives:** (a) no events feature at all (DEC-020 read strictly); (b) CSS/XPath
scraping of event listings; (c) manual curation of events.
**Rationale:** DEC-020 banned bespoke HTML scrapers because they break silently on
redesigns and cost a small team endless maintenance. JSON-LD is different in kind: it
is a published standard that sites emit deliberately for machine consumption, the
parser is generic across any compliant site rather than site-specific, and failure is
clean — no Event nodes means zero items and a logged run, never garbage. Nine event
sources were tested and none offered RSS/ICS/API, so the alternative was dropping the
feature. robots.txt was checked and permits crawling; only metadata plus a short
excerpt is stored, with attribution and links back (§61, DEC-015).
**Consequences:** Events have real dates, so the Events page is an upcoming-first
calendar. First ingest fetches up to 60 pages, then near-zero traffic. The catalogue
is general AI/developer/security events, not AI-governance-only — stated on the page.
Curated events remain possible later for governance-specific gatherings.

## DEC-025 — Production design: "Refined Intelligence Dashboard" (Direction A rev 2)
> **Superseded by DEC-033** (2026-11-25): the visual system is now "Watch Board".

**Decision:** Ship Direction A rev 2 as the production visual system: refined
navy/blue palette with tone-tinted KPI cards, animated radar brand mark (blue
structure, green sweep/blips), real flag + organization iconography, impact rings,
filled status pills, glowing map activity markers, module color-ticks, live-feed
indicators. Documented in DESIGN_SYSTEM.md.
**Alternatives:** the "Ink & Signal" warm-ink/serif terminal proposal
(docs/design/V2-DESIGN-DIRECTION.md); prototype Direction B (dense carbon terminal);
prototype Direction C (editorial paper). All three were built as live prototypes on
real data and compared in-browser by the owner.
**Rationale:** Owner judgment after side-by-side comparison: A preserved the liked
widget-dashboard concept while feeling premium and "alive"; B/C pushed too far toward
financial-terminal/publication registers.
**Consequences:** Two new runtime dependencies for authentic iconography —
`flag-icons` (countries) and `us-state-flags` (US states) — both bundling SVGs
locally (local-first preserved). The prototype playground and the serif font package
were removed. Semantic color meanings and all V1 accessibility rules carried over;
regulation "effective/enforcement" pill tone changed from red to green (in force =
healthy), with status text always present.
