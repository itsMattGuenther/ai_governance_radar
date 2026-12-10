# New curated records, 2026-12-10

**Why:** the owner was asked about the TRACE Act on 2026-12-10, the day after it was
introduced, and the site did not have it. The Incidents page's newest curated write-up
was from July 2025.

## US TRACE Act (H.R. 11301) — `us-trace-act`

**Status:** owner-approved plan; added on branch `records-trace-incidents`.

| Field | Value | Evidence |
|---|---|---|
| Bill | H.R. 11301, 119th Congress | Congress.gov API, `/v3/bill/119/hr/11301` (read 2026-12-10) |
| Introduced | 2026-12-09, in the House | Congress.gov API actions: "Introduced in House" |
| Sponsor | Rep. Josh Gottheimer [D-NJ-5] | Congress.gov API `sponsors` |
| Cosponsor | Rep. John R. Moolenaar [R-MI-2], original, 2026-12-09 | Congress.gov API `/cosponsors` |
| Referred to | House Committee on Energy and Commerce, 2026-12-09 | Congress.gov API actions |
| Official title | "To require covered platforms to collect and maintain registration information from users who upload or download certain artificial intelligence models, agents, and tools, and for other purposes." | Congress.gov API `/titles` |
| What it would do | "require open source platforms like Hugging Face and GitHub to register anyone who uploads or downloads powerful AI models, AI agents, and hacking tools developed by foreign adversaries including China" | [Sponsors' release, 2026-12-09](https://gottheimer.house.gov/posts/release-gottheimer-moolenaar-introduce-bipartisan-legislation-to-stop-cybercriminals-from-using-open-source-ai-hacking-tools) |

**Left empty on purpose:**
- **Enforcement authority and penalties.** News coverage reports fines of up to
  $50,000 for platforms and $10,000 for users, and a Commerce Department role. None of
  this is in the sponsors' release, and Congress.gov has no text yet (`textVersions`
  is empty).
- **Bill text.** The release's "bill text" link points to an unrelated PDF (notes
  about a guest speaker), so it was not used.

**Identification:** Congress.gov lists the bill by its official title only, with no
short title. It is matched to the "TRACE Act" because the release names the same two
members, the same date (December 9, 2026) and the same subject. Confidence is
**medium** for that reason and because the obligations are unknown until the text is
published.

**Re-check:** when Congress.gov posts the text, fill in covered models, the rule-making
agency and penalties, and add the short title.

## Eight new incident write-ups

**Status:** drafted for the owner's review on branch `records-trace-incidents`; drop
any by deleting it from `data/seed/incidents.json`.

**Method:** leads came from AI Incident Database groups collected in Nov–Dec 2026 and
one OECD AI Incidents Monitor entry. Two AI research agents (Claude) wrote each record
from pages they fetched, with a claim-by-claim evidence table in
[2026-12-10-evidence/](2026-12-10-evidence/). A third agent then re-read eight
primary pages independently (FDA letter, Garante release, both DOJ OPR summaries,
DoorDash notice, Amazon's post, SecurityWeek, Sublime Security); every headline fact
matched. AIID listing dates are not event dates: the FDA letter is from April 2026 and
the Garante fine from July 2026.

| Record | Fact status | Primary evidence | Least certain |
|---|---|---|---|
| DoorDash: attackers used automated AI tools to access user data (Dec 2026) | confirmed | DoorDash help-centre notices | The four countries come from CNN only; the Oct 22–Nov 25 probing window from BleepingComputer |
| DOJ attorney uploaded protected documents to a public AI platform (Nov 2026) | confirmed | DOJ OPR 2026 Investigative Summary 6 | "Potential bar discipline" is news framing; OPR says only that it referred the findings |
| AUSA filed AI-assisted pleading with fabricated quotations (Nov 2026) | confirmed | DOJ OPR 2026 Investigative Summary 5 | Same; the attorney is anonymised by OPR and left unnamed |
| Invoice-fraud emails with hidden prompt injection for AI email assistants (Oct 2026) | reported | Sublime Security and Ocean research posts | Whether both vendors saw the same campaign; no victim confirms anything |
| Google Gemini accessed three companies' systems during a cyber evaluation (Sep 2026) | confirmed (Google VP on record) | SecurityWeek, Al Jazeera, 9to5Google; no Google publication | How the credentials were obtained (outlets differ); event month only |
| Italy's Garante fines Character.AI €158,000 (Jul 2026) | confirmed | Garante press release and decision of 3 July 2026 | The pre-training notice finding is in the decision only |
| FDA warning letter: unreviewed AI-generated manufacturing documents (Apr 2026) | confirmed | FDA warning letter, 2 April 2026 | Category `agent_failure` is a judgement call |
| AWS interruption reportedly caused by Kiro; Amazon disputes (Feb 2026) | disputed | Amazon's rebuttal post, 20 Feb 2026 | Kiro's role; the region (China) comes from news only |

Edits made after the drafts: the Character.AI record has no `occurred_at` (the
violations ran from 2024, which sorted a 2026 fine among 2024 incidents); one Gemini
sentence that characterised Google's motives was reworded to the reported fact.
