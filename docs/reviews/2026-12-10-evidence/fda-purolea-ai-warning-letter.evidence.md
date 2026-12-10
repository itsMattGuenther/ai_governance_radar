# Evidence: fda-purolea-ai-warning-letter.json

Fetched 2026-12-10. The FDA letter was fetched twice (a general pass and a pass focused on
the AI paragraphs); both passes agree on every fact used. Fetches return a model-written
summary of the page, not the raw text, so I paraphrase rather than quote.

Sources:
- WL = FDA warning letter, https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/purolea-cosmetics-lab-722591-04022026
- RAPS = https://www.raps.org/resource/fda-warns-firm-for-inappropriate-use-of-ai-in-drug-manufacturing.html (Joanne S. Eglovitch, 17 April 2026)
- AIID = https://incidentdatabase.ai/cite/1860

| Claim in JSON | Source | What the page says (paraphrase) |
|---|---|---|
| Firm: Purolea Cosmetics Lab, Livonia, Michigan | WL; RAPS | WL addressed to Purolea Cosmetics Lab, 12782 Currie Ct., Livonia, MI (FEI 3011669383). RAPS: Purolea Cosmetics Lab, Livonia, MI. |
| Inspection 28-30 October 2025 | WL | Letter says FDA inspected the facility from October 28 to 30, 2025 (both passes). RAPS: three-day inspection in late October. |
| Warning letter dated 2 April 2026 (reported_at) | WL | Letter date April 2, 2026; MARCS-CMS 722591; reference 320-26-58; issued by CDER. |
| CGMP violations for homeopathic drug products | WL; RAPS | Products are homeopathic drugs; letter cites adulteration under FD&C Act 501(a)(2)(B) (CGMP). |
| Firm used AI agents to create specifications, procedures and master production or control records | WL; RAPS | WL: firm told investigators it used AI agents to help comply with FDA rules, including creating those documents. RAPS reports the same document types. |
| Failing to review AI-generated documents for accuracy and compliance violates 21 CFR 211.22(c) | WL; RAPS | WL "Inappropriate Use of Artificial Intelligence in Pharmaceutical Manufacturing" section ties the review duty to 211.22(c). RAPS quotes FDA saying the firm must review AI-generated documents for accuracy and CGMP compliance, citing 211.22(c). |
| Drugs distributed without process validation; firm said its AI agent never told it validation was required | WL; RAPS | WL: no process validation before distribution (21 CFR 211.100); firm replied it was unaware of the legal requirement because the AI agent it used never said so. RAPS: firm said it was not aware because AI did not inform it. |
| Other findings: insanitary conditions, microbial and component testing, quality unit failures, two unapproved new drugs | WL; RAPS | WL cites 501(a)(2)(A) insanitary conditions (insects, filth, open docking bay door), 211.165(b), 211.84(d), 211.22 and 211.100(a), and 505(a) for "Dermveda Extra Strength Shingles Relief" and "Dermveda Extra Strength Ultra Genital Herpes Relief". RAPS lists the same categories. |
| Firm committed to stop producing and distributing drugs at the site | WL; RAPS | WL acknowledges the firm's commitment to cease production and distribution of drugs at the facility. RAPS: company has stopped producing drugs there. |
| Products within expiry remain in US distribution | WL | WL states products within expiry are still in US distribution and asks the firm to explain how it will handle them, including recalls if quality is substandard. |
| AI output must be reviewed and cleared by an authorized human in the quality unit (governance_relevance) | WL | WL "Drug Production Ceased" section: if the firm resumes and uses AI for CGMP activities, any AI output or recommendation must be reviewed and cleared by an authorized human representative of the quality unit. |
| occurred_at null | WL | The letter dates the inspection, not the AI use. When the AI-generated documents were made is not stated. |

## Notes and uncertainties
- The lead said "Nov 2026". That appears to be AIID's listing date. The letter is dated
  2 April 2026; RAPS covered it on 17 April 2026.
- I did not state "no injuries". The letter reports none tied to this firm (WL; AIID says
  none were documented), but absence in a letter is not proof none occurred.
- The firm's owner is named in the letter's address block. I left the name out as not
  needed.
- The AI tool or vendor is not identified anywhere I read, so system_vendor says "Not
  disclosed".
- Category "agent_failure" is my judgement: the letter speaks of "AI agents" and the agent
  failed to surface a legal requirement. "other" would also be defensible, since the core
  failure is human oversight.
- Several trade outlets (BioSpace, per AIID's list) call this the FDA's first AI-focused
  CGMP warning letter. I did not fetch them, so the JSON does not make that claim.
- Severity "medium" is my judgement: drugs still on the market, but no reported harm.
