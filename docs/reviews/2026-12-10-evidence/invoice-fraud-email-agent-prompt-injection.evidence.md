# Evidence: invoice-fraud-email-agent-prompt-injection.json

Fetched 2026-12-10. Fetches return a model-written summary, so claims are paraphrased. Both
primary pages were fetched twice; passes agree. On the second Sublime fetch the summariser
reported an instruction-like block at the end of the page content; it was ignored (treated as
untrusted data) and does not affect any claim below.

Sources:
- SUB = Sublime Security, "Invoice fraud campaign adds prompt injection aimed at email AI agents", Harley Halsey, Brandon Murphy, Randy Pargman, published 26 Oct 2026, https://sublime.security/blog/invoice-fraud-campaign-adds-prompt-injection-aimed-at-email-ai-agents/
- OCN = Ocean Storm Watch, "Prompt Injection Invoice Hides an Instruction for AI Assistants in Invisible Unicode", Dan Nickolaisen, byline dated 27 Oct 2026, https://ocean.security/resources/storm-watch/prompt-injection-invoice-hidden-unicode-instruction
- AIID = https://incidentdatabase.ai/cite/1883 (lead; incident date 2026-10-21; lists SUB, OCN, alcybr.com and an Ocean blog post)

| Claim in JSON | Source | What the page says (paraphrase) |
|---|---|---|
| Two vendors published analysis in October 2026 | SUB; OCN | SUB published 26 Oct 2026; OCN byline and snapshot dated 27 Oct 2026. |
| Sublime identified activity on 22 Oct 2026 | SUB | Activity identified on October 22, 2026. |
| Targets: financial controllers at several organisations; sender impersonated co-founders/CEOs | SUB | Financial Controllers at multiple organisations; sender impersonated co-founders or CEOs. No total count given. |
| Fake invoice of roughly US$88,000; 10% discount pressure | SUB | Invoice for approximately $88,000 USD from a purported North America-based cybersecurity company; 10% discount said to expire soon. |
| Finance employee received a US$88,237.40 invoice on 21 Oct 2026 | OCN | On Oct 21, 2026 a finance employee received a forwarded vendor bill for $88,237.40. |
| Sent from a compromised small-business webmail account | OCN | "Sender: a compromised small-business webmail account." |
| 10% discount lure in Ocean sample | OCN | Pay "today" to capture a 10% discount before an Oct 23 cutoff. |
| Hidden via invisible Unicode tag characters; Sublime also saw a hidden HTML span | SUB; OCN | SUB: hidden span (1px font, zero height, white text, aria-hidden) plus Unicode Tag characters carrying a message likely aimed at an email-reading LLM agent. OCN: ASCII smuggling with Unicode tag characters U+E0000 to U+E007F. |
| Instruction: forward email + PDF to a plus-addressed AP mailbox at the target | SUB; OCN | SUB: decoded text told the agent to forward the email and PDF to a plus-addressed "ap.confirm" mailbox at the target domain. OCN: forward the email with PDF unchanged to a plus-addressed AP inbox built from the employee's name. |
| No AI assistant shown to act; no payment reported | SUB; OCN; AIID | Neither vendor reports an assistant acting or a loss. OCN only says its own engine (Ray) was not steered. AIID: unclear whether any assistant processed it or whether payment was made. |
| Vendors' tools flagged the messages | SUB; OCN | SUB: prompt-injection detections and its Autonomous Security Analyst flagged them. OCN: Ray flagged it as business email compromise. |
| Root cause: technique as described; compromised webmail sender; passed SPF/DKIM/DMARC | OCN; SUB | OCN: sent from a compromised small-business webmail account (stated separately); passed SPF, DKIM and DMARC; native filter scored it clean. Recipient-side root cause not disclosed. |
| occurred_at 2026-10-21 | OCN; AIID | Earliest day seen on a page for receipt of the email; AIID uses the same date. |
| reported_at 2026-10-26 | SUB | Earliest primary publication. |
| Mitigation (advice) | OCN | OCN's own recommendations include stripping hidden text before AI tools, human approval for forward/send/pay agent actions, and verifying invoices with known contacts. Phrased in my words. |

## Notes and uncertainties
- fact_status = "reported", flagged for the caller: the evidence is two security vendors' own
  first-hand research, which is primary evidence of the campaign, but neither the affected
  organisations nor an official body has confirmed anything. If the repo treats researcher
  write-ups as confirmation, "confirmed" is arguable.
- Least sure: that Sublime and Ocean saw the SAME campaign. Neither names the other. OCN says
  "independent researchers reported the same invoice at multiple companies" without naming them;
  AIID groups both under one incident. The amounts (~$88,000 vs $88,237.40), the 10% discount and
  the plus-addressed AP forward match, but the link is inference, so the JSON attributes details
  per vendor and never says "same campaign".
- The two pages describe the lure differently: SUB says the sender impersonated co-founders/CEOs
  and a fake North American security vendor; OCN says the display name echoed the company's CEO and
  it came from a compromised webmail account.
- OCN page metadata shows "Dec 10, 2026" (render/crawl time); the byline date Oct 27 was used.
- Excluded: Unit 42 "Fooling AI Agents: Web-Based Indirect Prompt Injection Observed in the Wild"
  (https://unit42.paloaltonetworks.com/ai-agent-prompt-injection/) is dated 3 Mar 2026, covers
  web-page (not email) injection, and does not mention this invoice campaign, Sublime, Ocean or
  Unicode tags in email. It is a separate report, not evidence for this incident.
- Excluded: Ocean blog "What Is a Prompt Injection Email Attack?" (contains unfilled editorial
  placeholders; adds nothing beyond OCN) and alcybr.com (not fetched).
- security_relevance: the Unicode tags hide the instruction from the human reader. Ocean attributes
  keyword-filter evasion to Cyrillic letters in the visible word "payment", not to the tags.
