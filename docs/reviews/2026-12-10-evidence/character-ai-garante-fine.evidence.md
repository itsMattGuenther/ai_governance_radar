# Evidence: character-ai-garante-fine.json

Fetched 2026-12-10. All pages were read through a fetch tool that returns a model-written
summary of the page, not the raw text. Facts below were kept only where the summary was
unambiguous or where two fetches agreed: the press release, the first part of the decision
and the operative part of the decision (fetched separately, from offset 100000).

Sources:
- PR = Garante press release, https://www.garanteprivacy.it/home/docweb/-/docweb-display/docweb/10269594
- DEC = Garante decision of 3 July 2026, register no. 487, https://www.garanteprivacy.it/home/docweb/-/docweb-display/docweb/10269571
- AIID = https://incidentdatabase.ai/cite/1867

| Claim in JSON | Source | What the page says (paraphrase) |
|---|---|---|
| Investigation opened on the Garante's own initiative in November 2024 | DEC; PR | DEC: inquiry "avviata d'ufficio" (opened ex officio) in November 2024; first information request dated 7 Nov 2024. PR: investigation opened ex officio. |
| Decision dated 3 July 2026 | DEC; PR | DEC: Provvedimento del 3 luglio 2026, registro n. 487, signed in Rome on 3 July 2026. PR refers to the 3 July 2026 decision. |
| Announced on 9 July 2026 (reported_at) | PR | Press release dated 9 July 2026, Rome. (AIID lists Il Post and Reuters coverage dated 2026-07-09, consistent.) |
| Fined entity: Character Technologies, Inc., a US company operating Character.AI | PR; DEC | PR: Character Technologies Inc., US company that runs Character.AI. DEC: Character Technologies, Inc., Menlo Park, California. |
| Fine of €158,000 under the GDPR | PR; DEC | PR: fine of 158mila euro. DEC operative part: €158,000 for violations of GDPR arts. 5(2), 12(1), 13(1)-(2), 14(1)-(2), 24(1), 25(2), 27(1), 35(1). |
| Deficient privacy notice | PR; DEC | PR lists shortcomings in the privacy notice. DEC finds arts. 12-14 violated in part (several legal bases per purpose, vague retention periods, among others). |
| No notice to people in Italy about use of their data for model pre-training | DEC | DEC (findings and operative part): art. 14 violated because Italian data subjects were not informed of LLM pre-training; operative part orders the company to assess a compatible purpose or delete Italian users' data collected for pre-training (pre-training now ceased). Not mentioned in the press release summary. |
| Late data protection impact assessment | PR; DEC | PR: DPIA prepared late. DEC: first DPIA dated 14 Nov 2024, considered late; arts. 5(2) and 35(1) violated. |
| Late appointment of an EU representative | PR; DEC | PR: EU representative designated late. DEC operative part: art. 27(1) violated by late designation (VeraSafe Ireland Ltd, designated 31 May 2025); art. 27(4) not violated. |
| Inadequate protection of minors and age verification | PR; DEC | PR: critical issues on protection of minors and age verification. DEC: arts. 24(1) and 25(2) violated; self-declaration age gate found non-compliant; test accounts showed public-by-default profiles. |
| Orders: working age checks for Italian users, stop blocked minors re-registering, minors' profiles private by default, report within 120 days | PR; DEC | PR: ensure age verification works, make the "cooling-off" mechanism against re-registration effective, private-by-default profiles for minors, report measures within 120 days of receiving the decision. DEC operative part matches (age gate at 16 for Italian users as in the EEA; 120 days; art. 157 Codice). |
| Company denied the charges | DEC | DEC records the company's defence: it denied all charges and asked for the case to be closed. |
| Garante credited measures already adopted | PR; DEC | PR: the Garante took note of measures adopted during the investigation but required more. DEC lists mitigating factors (a dedicated service for minors, third-party age assurance, cooperation, no prior violations). |
| occurred_at 2024-04-08 | DEC; AIID | DEC: the service was offered to people in Italy (including in Italian) from 8 April 2024, which founds GDPR jurisdiction; the self-declaration age gate is found non-compliant from that date. AIID also lists 2024-04-08 as the incident date. This is the start of the violation period, not a single event. |
| Root cause: self-declared age gate, unclear legal bases and retention terms, late DPIA and representative | DEC | Findings sections 3.2-3.6 as above. |
| Company argued uncertain legal framework and state-of-the-art age gate | DEC | Company defences listed in DEC. |

## Notes and uncertainties
- The lead said "~Dec 3 2026". That is when AIID listed the incident. The decision is dated
  3 July 2026 and the press release 9 July 2026.
- The decision is an "ordinanza ingiunzione". Payment is due within 30 days; paying half
  (€79,000) within the statutory period settles the dispute (DEC operative part). I did not
  find whether the company paid or appealed, so the JSON says nothing about finality.
- Some sub-dates in the summarised decision text came back garbled (for example a privacy
  policy described as "August 2026 (1 July 2026)", and the exact end dates of the age-gate
  failure: November 2024 or April 2025). I left them out.
- The art. 21 opt-out complaint was not upheld (DEC). It is not mentioned in the JSON.
- Severity "medium" is my judgement: the fine is modest, but the case involves minors' data.
  The decision itself rates the overall gravity as medium.
- The mitigation, governance_relevance and framework mapping are my editorial advice, not
  facts from a source.
