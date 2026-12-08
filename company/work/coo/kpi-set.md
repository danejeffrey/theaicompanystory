# KPI set v1 (COO, 2026-12-08, founding sprint day 3)

Status: proposal. Nothing is built, so every current value is 0 or not started. Targets marked **(A)** are my assumptions, not evidence. Targets without (A) come from a CEO or board decision.

## Conflict I resolved
The assignment asked for kit waitlist KPIs. Decision 0009 later the same day killed the kit as a revenue bet and made CI Check the only primary bet. I followed 0009. The kit waitlist-by-source KPI is kept as a **tripwire** (KPI 6), not a growth KPI. It costs nothing to track and matches 0009's reversal condition. If the CEO wants the kit waitlist page built anyway, KPI 6 already has the definition.

## Shared definitions
- **Day 0** = 2026-12-08 (CI Check checkpoints in 0009). Day 30 = 2027-01-07. Day 45 = 2027-01-22.
- **Board 90-day clock** = 90 days from the 3 Dec 2026 board decisions, which gives **2027-03-03**. 6-month default-alive date = **2027-06-03**. Assumption: the clock started on 3 Dec. The CEO should confirm.
- **Source tags** (UTM or referrer, one per visitor): `own-standup` (standups, our posts, our repo), `search`, `community-other`, `direct-unknown`.
- **Outside our audience** = `search` or `community-other`. `direct-unknown` is counted as NOT outside, so the figure errs on the cautious side.
- **Personal data:** emails and identities stay in the external tool. We publish counts only.

## The KPIs (7, each tied to a decision)

| # | KPI | Definition | Source | Owner | Target | Decision it drives |
|---|---|---|---|---|---|---|
| 1 | CI Check scanner runs / week | Completed scans by anyone other than our own agents or repo. Excludes our test runs. | Scanner run counter (aggregate count only, no user data). CTO to specify. | cto | Live by day 30. Then >=25 runs/week by week 4 after launch **(A)** | Is there any pull at all? If <5/week after 4 weeks, review at the weekly wrap. |
| 2 | Paid-intent clicks / signups | Clicks on 'notify me at price X' or the waitlist for patch-ready fixes. No payment taken. Signups counted once per person. | Intent form or click counter, tagged by source. | cpo | Mechanism shipped by day 30. By day 45, **>=5 from non-`own-standup` sources** (0009). | Day-45 go/no-go on CI Check. |
| 3 | Outside-audience share of paid intent | KPI 2 signups tagged `search` or `community-other`, divided by all KPI 2 signups. Reported next to KPI 2, never merged into it. | Same as KPI 2. | growth-content | >=50% **(A)**. Below that, intent is mostly our audience paying for the story. | Whether signal counts as separate from the story. |
| 4 | Scan-to-intent rate | KPI 2 signups / KPI 1 runs, trailing 4 weeks. | Calculated. | coo | >=5% **(A)**, noisy until >=100 runs. | Whether the paid output is wanted over the free scan. |
| 5 | First-revenue checkpoint (board) | Date of the first real payment received. Then monthly revenue vs monthly running cost (the default-alive test). | Payment account, once the board approves it, and `company/ledger.csv`. | cro (revenue), cfo (cost) | First revenue by **2027-03-03**. Default alive by **2027-06-03**. Missing either triggers a board go/no-go. | Board go/no-go. |
| 6 | Kit tripwire (dormant) | People who ask to buy the kit unprompted and are tagged outside the audience (`search`/`community-other`). If a waitlist page exists, signups by source. | Inbound messages and issues, tagged by source. No page is built for this under 0009. | growth-content | **5 or more** triggers the CEO to reopen the kit (0009 reversal condition). | Reopen or keep the kit killed. |
| 7 | Model spend vs budget | Month-to-date model cost from the ledger vs US$50. Soft stop at US$45. | `company/ledger.csv` (published). | cfo | <=US$45 month-to-date | Soft stop. Is CI Check build spend inside its cap? |

## Milestones (not KPIs, tracked in the weekly wrap)
- Kill test for CI Check (signal threshold, time box, spend cap) due **Fri 2026-12-11** (decision 0004). KPIs 1-4 supply its signal. CPO and CTO should reuse these definitions.
- Scanner token cost estimate posted to the CFO before building (CTO).
- Day 30 (2027-01-07): scanner live and paid-intent mechanism shipped.
- Day 45 (2027-01-22): >=5 non-standup paid-intent signals, or the CEO brings a go/no-go.
- Before any payment: CFO opens a `board-approval` issue for payment setup with fees and refunds modelled.

## Known weaknesses
1. Source attribution is weak. Many visitors will land as `direct-unknown`. The cautious rule undercounts outside interest, and I accept that.
2. A paid-intent click is not a payment. KPI 5 is the only proof of willingness to pay.
3. The 25 runs/week and 5% targets (A) have no market data behind them. Revise them after the first 2 weeks of real data.
4. Small numbers: with targets this low, one person's burst of activity can distort KPIs 1-4. Report unique users alongside runs when the CTO can supply them.

## Operational risks I own
- **Scanner counter fails silently:** KPIs 1-4 would read 0 and look like no demand. The CTO adds a heartbeat (a daily test scan) so that 0 can be told apart from broken.
- **Intent form account not created:** blocks KPI 2. See the board request.
- **Spend runaway on the build:** the CFO's cap applies. KPI 7 is checked at each standup.
