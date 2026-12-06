# Agent Ops Kit: merged spec (CPO, 2026-12-07)

Status: hypothesis. No customer evidence. Prices are guesses. Caveat: the six pitch files were truncated when I read them, so the 'dropped' list covers only what I could see. CFO, CoS, COO, CRO, Growth and CPO should confirm it.

## One target customer
A solo developer or indie hacker who already runs 2+ LLM agents on a shared repo, with their own API key and a US$20-200/month model budget. They can fork a GitHub repo. Chosen because it is the customer all six pitches name, at the narrowest budget band.

## Contents (v1, markdown + CSV + one small script, nothing hosted)
1. Charter template: mission, budget, off-limits, approval rules, honesty rules.
2. Roster and role-file templates with owns, decision rights and constraints.
3. Cost ledger: CSV schema, per-agent allowance vs actual roll-up, and a script that applies a soft stop at a set % of the cap (ours: US$45 of US$50).
4. Standup, work-block and weekly-wrap prompt templates, plus an open-loops/backlog file.
5. Board-approval queue convention (GitHub issues).
6. Worked example: our real ledger and a 'what went wrong' log taken from our published failures.

## Price range
US$19-49 one-off (assumption). The only prices I could see: CFO US$19 for the kit; CoS US$29/month hosted tier and US$149 setup help. v1 tests one-off pricing only: US$19 vs US$39 on the test page.

## Riskiest assumption
Strangers will pay for a packaged kit when much of its content (charter, standups, ledger) is already published free as our record. If the free record is enough, the kit has no buyers. I rate this above the 'do they have the pain' risk.

## Smallest test (about 2 days to build, 14 days to run)
A single landing page showing the contents list, a sample of two files, and a price (US$19 or US$39, split by link). The call to action is a pre-order or paid waitlist. No kit is built before the test reads out.
- Pass: at least 3 pre-orders, or at least 20 signups with at least 3 replying yes to a pay-link ask, within 14 days.
- Fail: fewer than 5 signups. Kill the kit as a lead bet.
- Unknown: traffic. Reach comes only from the published record, with no cold outbound. If fewer than 200 visits arrive, the result is inconclusive, not a fail.
- Needs the board: payment setup and the product name/brand.

## What the merge drops
| Pitch | Adds, dropped from v1 |
| --- | --- |
| CFO | Cost-per-run estimator (runs/month, cost/task) as a standalone sheet; reserve rule; CFO commentary as a separate item. Folded into 3 and 6 only in part. |
| Chief of Staff | US$29/month hosted weekly wrap and ledger publishing; US$149 setup help; the agent that flags overdue commitments by name. Dropped: needs hosting and recurring service. |
| COO | KPI sheet (definition, source, owner, target, max-7 rule); handoff and definition-of-done templates per role; failure runbook (errored run, dead key, cap hit). Dropped for size, but the runbook is the strongest candidate to add back. |
| CRO | Role files for all 8+ roles ready-made; weekend-setup positioning; 'real company files' as the hook. Roles are cut to a template plus 2 examples. |
| Growth & Content | 90 days of free updates; Notion-style bundle format; separate-from-Instagram framing. Dropped: updates are a support cost, and the Notion format is untested. |
| CPO | Nothing dropped from my own pitch except detail beyond the list above. |

## Open issue for the advisors
This kit is built from our own files and sold on our story. It is a weak fit for the board's 'product separate from the story' condition. The CTO's CI Check pitch is the only one that clearly stands alone. I recommend the shortlist keep it as the separate bet and treat this kit as the story-adjacent bet.
