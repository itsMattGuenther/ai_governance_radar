# Evidence: doordash-ai-assisted-breach.json

Fetched 2026-12-10. Fetches return a model-written summary, so claims are paraphrased. DoorDash's
three help-centre notices (consumer, Dasher, merchant) carry no publication date; the URL slug says
"november-2026". CBC (403) and cnn.com (451) could not be fetched; CNN's copy was read via ABC7's
syndication. No regulator or attorney-general filing was found.

Sources:
- DDC = DoorDash Help, consumers, https://help.doordash.com/en-us/consumers/article/november-2026-security-incident
- DDD = DoorDash Help, Dashers, https://help.doordash.com/en-us/dashers/article/dx-november-2026-security-incident
- DDM = DoorDash Help, merchants, https://help.doordash.com/en-us/merchants/article/what-merchants-should-know-doordash-security-incident
- BC = BleepingComputer, Lawrence Abrams, 3 Dec 2026 (updated same day), https://www.bleepingcomputer.com/news/security/doordash-discloses-data-breach-caused-by-ai-powered-cyberattack/
- ABC = ABC7 Los Angeles, Laura Sharman / CNN Wire, Friday 4 Dec 2026, https://abc7.com/story/doordash-says-customer-information-exposed-ai-assisted-data-breach/20117914/
- FOX = FOX 5, Amanda Hurley, 7 Dec 2026, https://www.fox5ny.com/news/doordash-ai-attack-exposed-customers-addresses-names-email-addresses (corroboration only)
- AIID = https://incidentdatabase.ai/cite/1871 (lead)

| Claim in JSON | Source | What the page says (paraphrase) |
|---|---|---|
| Disclosed 3 Dec 2026 | BC; ABC | BC published 3 Dec 2026. ABC (dated Friday 4 Dec) says DoorDash revealed the breach "Thursday", i.e. 3 Dec. |
| Discovered in November; unauthorized actors used automated AI tools to access user information | DDC; DDD; DDM | All three: "In November" DoorDash discovered unauthorized actors used AI tools to gain access to information about its users; investigation indicates automated AI tools. |
| Most data was contact info (names, emails, phones, delivery addresses / drop-off locations) | DDC; DDD; DDM | Data "varied"; the vast majority was contact information of those types. |
| Small subset of Dashers: delivery counts, first-delivery date, certain referral bonus amounts | DDD; BC | DDD lists these for a relatively small subset of Dashers; BC repeats it. |
| No passwords, payment card data or full bank account info accessed | DDC; DDD; DDM | Stated on all three notices (Dashers/consumers also: no government ID or driver's licence data). |
| Closed the vulnerability, patched systems, notified affected users, contacted law enforcement, engaged independent cybersecurity firm | DDC; DDD; DDM | All list these steps; "directly notified affected users as required". |
| Actors probed systems for vulnerabilities between 22 Oct and 25 Nov 2026 | BC | BC, under "The investigation determined", citing a DoorDash notification shared with BC: actors probed systems for vulnerabilities in that window. BC update note says the timeline was clarified on 3 Dec. |
| Affected users in US, Canada, Australia, New Zealand | ABC (CNN) | CNN's own narration of DoorDash's disclosure names those four countries. Not stated on DoorDash's notices or in BC. |
| Number affected and vulnerability not disclosed | DDC; BC; ABC | None gives a count; BC says DoorDash shared no technical details of the vulnerability. |
| Attacker identity/motive unknown (root_cause) | DDC; DDD; BC | DoorDash says it has no evidence of the identity or motive. |
| fact_status confirmed | DDC; DDD; DDM | The affected company's own notices. |
| occurred_at null | DDC; BC | DoorDash gives only "In November" (discovery); BC says DoorDash has not said when attackers first gained access. The 22 Oct date is the start of a probing window, not a confirmed access date, so it is in the prose only. |

## Notes and uncertainties
- Least sure: the 22 Oct to 25 Nov window. It comes only from BleepingComputer relaying DoorDash's
  notification, worded as "probed for vulnerabilities"; a search summary attributed a similar
  window to Bloomberg as the period data was taken, but Bloomberg was not fetched. AIID's incident
  date 2026-10-22 appears to come from this window.
- Countries come only from CNN wire copy (via ABC7); DoorDash's own notices do not list countries.
- The JSON says "users", not "customers": BC notes DoorDash confirmed Dashers were affected but did
  not say whether customers or merchants were; CNN and the consumer notice frame it as user data.
- The role of AI rests on DoorDash's own statement; no technical detail on the tools has been
  published. Severity "high" reflects a confirmed personal-data breach across four countries with
  an unknown count; contact data only, which could argue for "medium".
- Framework mapping is editorial: nist-genai-profile only (AI-enabled offensive cyber capability);
  DoorDash was the victim, not the deployer of the AI.
