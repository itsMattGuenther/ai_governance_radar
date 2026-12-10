# Evidence: doj-attorney-public-ai-confidential-upload.json

Fetched 2026-12-10. The OPR page was fetched twice (a general pass and a targeted pass); both
agree. Fetches return a model-written summary of the page, so I paraphrase rather than quote.

Sources:
- OPR6 = https://www.justice.gov/opr/2026-investigative-summary-6 (page shows "Updated November 17, 2026"; no other date)
- BLAW = Bloomberg Law, Ben Penn, 17 Nov 2026, https://news.bloomberglaw.com/us-law-week/use-of-ai-leads-two-doj-lawyers-to-face-potential-bar-discipline
- ABA = ABA Journal, 19 Nov 2026, https://www.abajournal.com/news/article/two-doj-lawyers-face-potential-discipline-over-ai-use
- AIID = https://incidentdatabase.ai/cite/1875 (this AIID incident covers only Summary 6)
- OPR index = https://www.justice.gov/opr/investigative-summaries (lists Summary 6 as failure to follow Department policy, disclosure of confidential information to a third party, and failure to obey a tribunal's order)

| Claim in JSON | Source | What the page says (paraphrase) |
|---|---|---|
| OPR published an anonymized summary | OPR6; ABA | OPR6 does not name the attorney. ABA: neither lawyer is named in the report. |
| Attorney used a public AI platform for government work without approval | OPR6 | Summary describes his unapproved use of a public AI platform to help with government work. |
| A Department component reported the matter after an upload of a document with a protective-order header | OPR6 | A Department component reported potential misconduct; the attorney had uploaded a document whose header showed it was covered by a tribunal's protective order. |
| Further review found more uploads: a second protected document and files with employees' PII, including medical information | OPR6 | Later review found additional uploads, including a second document under the same order and documents with Department employees' personally identifiable information, including medical information. |
| Reckless violation for using the platform against Department policy | OPR6; BLAW | OPR6: reckless violation of professional conduct rules by using the public platform in violation of policy. BLAW also reports a "recklessly" finding. |
| Knowing violation of the rules and the protective order by uploading confidential and protected documents | OPR6 | OPR found knowing and intentional violation for uploading confidential Department documents, and knowing violation of the rules and the tribunal's order for uploading the two protected documents. |
| Referred to the Professional Misconduct Review Unit | OPR6; BLAW; ABA | OPR6: findings referred to the PMRU. |
| PMRU can recommend action to state bar authorities (attributed to news) | ABA; BLAW | ABA: the PMRU can make recommendations to state bar authorities. BLAW says the same. OPR6 itself does not describe the PMRU's role. |
| reported_at 2026-11-17 | OPR6; BLAW | OPR6 page updated 17 Nov 2026; Bloomberg Law article dated 17 Nov 2026. AIID lists Reuters coverage on 18 Nov 2026. |
| occurred_at null | OPR6 | No date for the conduct is given anywhere I read. |

## Notes and uncertainties
- I split candidate 3 into two records. The lead ("two DOJ lawyers ... over AI use in
  filings") combines two separate OPR summaries about two different attorneys: Summary 5
  (AI-fabricated quotations in a filing, plus lack of candor) and Summary 6 (this record:
  uploads of protected data to a public AI platform). Only Summary 5 concerns a filing. AIID
  1875 covers Summary 6 only. Merge the records if one entry is preferred.
- "Potential bar discipline" is how the news framed it. OPR's page says only that the
  findings were referred to the PMRU, so the title avoids "bar discipline" and the JSON
  attributes the bar role to news reports.
- The tribunal, the AI platform, the attorney's component and the dates of the conduct are
  not disclosed.
- AIID's incident date (2026-11-17) is the publication date, not the conduct date.
- Severity "medium" is my judgement: sensitive data left the organization, but the number of
  documents is limited and no onward misuse is reported. The existing seed record for the
  Samsung ChatGPT leak is rated "high"; raise this if you want consistency with it.
