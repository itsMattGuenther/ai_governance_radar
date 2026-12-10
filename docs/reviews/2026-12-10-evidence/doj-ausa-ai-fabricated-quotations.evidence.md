# Evidence: doj-ausa-ai-fabricated-quotations.json

Fetched 2026-12-10. Fetches return a model-written summary of the page, so I paraphrase
rather than quote.

Sources:
- OPR5 = https://www.justice.gov/opr/2026-investigative-summary-5 (page shows "Updated November 17, 2026")
- BLAW = Bloomberg Law, Ben Penn, 17 Nov 2026, https://news.bloomberglaw.com/us-law-week/use-of-ai-leads-two-doj-lawyers-to-face-potential-bar-discipline
- ABA = ABA Journal, 19 Nov 2026, https://www.abajournal.com/news/article/two-doj-lawyers-face-potential-discipline-over-ai-use
- OPR index = https://www.justice.gov/opr/investigative-summaries (lists Summary 5 as alleged violations of the duty of candor)

| Claim in JSON | Source | What the page says (paraphrase) |
|---|---|---|
| Anonymized OPR summary about an Assistant US Attorney | OPR5 | Subject is an AUSA; not named; court and case not identified. |
| Used an AI platform to help draft a pleading that misrepresented holdings and contained fabricated quotations | OPR5; BLAW | OPR5: the AUSA used an AI platform to help draft a pleading that misstated case holdings and included fabricated quotations. BLAW: brief containing AI-generated fabricated quotes. |
| After the court ordered a response, the follow-up brief blamed inadvertently filing a draft and did not disclose AI use | OPR5 | After the court ordered the government to respond, his brief attributed the errors to inadvertently filing a draft document and did not disclose that AI use caused them. |
| False and misleading statements about generative AI use at a hearing | OPR5; ABA | OPR5: false and misleading statements at a hearing about his generative AI use. ABA: misleading statements to a judge about how AI-generated errors got into a filing. |
| Knowing and intentional violation of professional conduct obligations and duty of candor | OPR5; BLAW | OPR5 concluded he knowingly and intentionally violated his obligations under the rules and his general duty of candor (two violations: the brief and the hearing statements). BLAW quotes "knowingly and intentionally violated". |
| Referred to the Professional Misconduct Review Unit | OPR5 | Findings referred to the PMRU; no bar referral is mentioned on the page. |
| PMRU can recommend action to state bar authorities (attributed to news) | ABA; BLAW | ABA and BLAW describe the PMRU's ability to make recommendations to state bars. |
| A US Attorney's Office reported the matter | OPR5 | A US Attorney's Office reported the allegations to OPR. |
| reported_at 2026-11-17 | OPR5; BLAW | OPR page updated 17 Nov 2026; Bloomberg Law article same date. |
| occurred_at null | OPR5 | No dates for the filing or hearing are given. |

## Notes and uncertainties
- This record is half of candidate 3; see the note on the split in
  doj-attorney-public-ai-confidential-upload.evidence.md. AIID 1875 does not cover this
  summary, so it is not cited here.
- Bloomberg Law names the attorney, his district, his firing in March, and a later reprimand
  by a judge, based on its own earlier reporting. OPR's summary is anonymized, so the JSON
  leaves all of that out. Do not add the name without a primary source (for example the court
  order).
- Bloomberg Law says the brief was filed in defence of the government against a lawsuit, so
  this was probably civil litigation. That is why the title says "Assistant US Attorney"
  rather than "prosecutor".
- The AI platform is not named.
- Severity "medium" is my judgement: no reported effect on the case outcome; the main harm is
  to the court's trust and the integrity of the record.
