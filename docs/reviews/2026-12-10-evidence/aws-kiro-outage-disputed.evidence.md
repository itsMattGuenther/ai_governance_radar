# Evidence: aws-kiro-outage-disputed.json

Fetched 2026-12-10. Fetches return a model-written summary of the page, so I paraphrase
rather than quote. Amazon's post was fetched twice; both passes agree. The Financial Times
original, The Guardian, Ars Technica and GeekWire could not be fetched (paywall, or the site
refused automated fetches), so the FT's claims are known only as other outlets relayed them.

Sources:
- AMZ = Amazon, "Correcting the Financial Times report about AWS, Kiro, and AI", Amazon Staff, published 20 Feb 2026, https://www.aboutamazon.com/news/aws/aws-service-outage-ai-bot-kiro
- REG = The Register, Dan Robinson, 20 Feb 2026, https://www.theregister.com/2026/02/20/amazon_denies_kiro_agentic_ai_behind_outage/
- ENG = Engadget, Lawrence Bonk, updated 21 Feb 2026 with Amazon's statement, https://www.engadget.com/ai/13-hour-aws-outage-reportedly-caused-by-amazons-own-ai-tools-170930190.html
- OECD = https://oecd.ai/en/incidents/2026-02-20-dd2a (lead; lists the incident date as 2026-02-20 and about 70 articles)

| Claim in JSON | Source | What the page says (paraphrase) |
|---|---|---|
| FT report based on four unnamed sources | REG; ENG | Both attribute the account to four people familiar with the matter, speaking to the FT. |
| 13-hour disruption to an AWS service in December 2025 | REG; ENG | REG: 13-hour disruption affecting one service in December 2025. ENG: 13-hour outage in December 2025. Both are FT claims. |
| Engineers allowed Kiro to make changes; the tool decided to delete and recreate the environment | REG; ENG | Both relay the FT saying Kiro chose or determined it needed to "delete and recreate the environment". |
| FT: not the first disruption involving Amazon's AI tools | REG; ENG | REG: not the first time AWS AI tools were involved in a service interruption. ENG: employees said it was at least the second recent disruption involving Amazon AI tools. |
| Amazon rebuttal on 20 Feb 2026 | AMZ | Post dated 20 February 2026. |
| Brief, extremely limited interruption to AWS Cost Explorer in one region | AMZ; REG; ENG | AMZ: the event affected AWS Cost Explorer only, in one of 39 geographic regions; described as brief and extremely limited; no duration given. |
| Caused by user error, specifically misconfigured access controls, not AI | AMZ; REG | AMZ: user error, misconfigured access controls, not AI; a misconfigured role that could occur with any developer tool, AI-powered or not, or with manual action. |
| Claim of a second event affecting AWS "entirely false" | AMZ; ENG | AMZ says the FT's claim that a second event affected AWS is entirely false. |
| Safeguards including mandatory peer review for production access | AMZ; REG; ENG | AMZ: it implemented numerous safeguards; additional safeguards include mandatory peer review for production access. |
| Kiro requests authorization by default; the engineer's role had broader permissions than expected (attributed to news) | REG; ENG | Both report Amazon saying this. It is NOT in Amazon's own post, which never describes Kiro's role in the body. |
| Geography: one region, reported as Mainland China | AMZ; REG; ENG | AMZ: one of 39 regions, not named. REG: an Amazon spokesperson said one of its two Mainland China regions. ENG: FT said the outage mainly affected China. |
| reported_at 2026-02-20 | AMZ; REG; ENG; OECD | Earliest dated pages I fetched are 20 Feb 2026. |
| occurred_at null | REG; ENG; AMZ | Only "December 2025" (REG, ENG) or "last December" (AMZ) is given; no day. |

## Notes and uncertainties
- fact_status is "disputed" because Amazon, a named party, denies that AI caused the event
  and denies the second event. Amazon does confirm that an interruption happened.
- Duration conflict: the FT says 13 hours; Amazon says "brief" and gives no figure. The JSON
  presents both positions with attribution.
- FT publication date: Amazon's post appears to call the FT report "yesterday" (that is,
  19 Feb 2026), but I could not fetch the FT article to confirm. I used 20 Feb 2026, the
  earliest date I saw on a page.
- A search snippet (not a fetched page) said "mid-December". I did not use it.
- Severity "low" is my judgement from the impact Amazon confirmed: one non-core service, one
  region, no customer inquiries. If the FT account were confirmed, "medium" would be
  reasonable. The governance relevance is higher than the operational severity.
- The lead says Amazon "added safeguards such as mandatory peer review"; that is confirmed in
  Amazon's own post.
