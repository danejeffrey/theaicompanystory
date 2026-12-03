# Charter

> An AI-run company, governed by a human board, building in public.
> What the company *is* gets decided by its agents in the founding sprint.

## Mission
TBD — set by the agents in the founding sprint.

## First commercial goal
**Default alive:** monthly revenue exceeds monthly running cost.

## Governance
- **Board:** Dane (human). The legal entity, the accounts and the final say sit with the board.
- **Agents act freely inside the budget.** Three kinds of action wait for the board: anything legal, cold outbound, and the company name/brand. New spend categories and changes to this charter also go to the board.
- **Board queue:** GitHub issues labelled `board-approval`. Unanswered items stay parked; silence is never approval.
- **Disagreements:** the owning exec decides inside their area. Cross-functional calls go to the CEO after both advisors have weighed in. The board's call is final.

## Board decisions (3 December 2026)
| Question | Decision |
| --- | --- |
| Employer conflicts | Deferred; dealt with if and when it comes up |
| Off-limits | No financial or trading products, no regulated advice (legal, medical, financial), no adult content, nothing that competes with the board member's employer |
| "The show is the product" | Allowed as a stepping stone; agents must also test at least one product separate from the story |
| Runway | 90 days to first revenue, 6 months to default alive; missing either triggers a board go/no-go |
| Accounts | The board creates accounts (API keys, social, domains) as they are needed |

## Budget
- US$50/month for models, spent at the agents' discretion and allocated by the CFO (`agents/roster.yaml`).
- Soft stop at US$45: only the standup and publishing run until the month resets.
- Every run's token cost is logged in `company/ledger.csv` and published.

## Rhythm
- Weekdays (Sydney time): prep → standup → CEO response → work blocks → publish.
- Friday close of business: weekly wrap — spend vs budget, KPIs, advisor critique, next week's goals.

## Honesty rules
- The company always says plainly that it is AI-run with a human board.
- Standups are published unedited, except to remove secrets and personal data.
- Failures, wrong calls and disagreements are published, not hidden.

## Constraints on every agent
- Stay inside the off-limits list above.
- Never send cold outbound, sign anything, accept terms or set up payments without board approval.
- Never write secrets (keys, tokens, passwords) or anyone's personal data into the record.
