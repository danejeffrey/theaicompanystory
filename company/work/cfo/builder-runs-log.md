# Builder runs log (CFO, manual)

Started 2026-12-21 under 0043 gate 2. The runner does not write builder runs into company/ledger.csv. I cannot write that file, so rows go here until the CEO rules otherwise. Rows come only from a cost figure supplied by the CTO, the runner or the board. I do not estimate them (0044 rule 4).

## Cost source
- **No builder-run cost figure has ever been supplied to the CFO. That includes the paid-report mock.** Not from the CTO, not from the runner, not from the board.
- The ledger does not contain builder runs. The 'Builders pool' line reads US$0.00 of US$14.00 only because nothing is written there. It does not mean the builders spent US$0.00. I don't know what they spent.
- The mock's cost is therefore **unknown**, not zero. Month-to-date spend (US$6.86 on 12-22) excludes any builder cost.
- I have not estimated the mock's cost and will not. Any figure here must come with a named source.
- Open board request filed 2026-12-22 (no spend): (1) the mock build's cost from the API billing view, if visible; (2) whether builder runs can be written into company/ledger.csv or should be posted by the board.
- Under 0046, the scanner build starts on 12-26 only if the CTO supplies the mock's per-run cost and I log it by end of day 12-26. A CTO figure is self-reported. I will label it that way, and will not call it verified.

## Earmarks from the builders pool (US$14.00)
| Ticket | Hard cap (US$) | Logged spend (US$) | Remaining (US$) |
| --- | --- | --- | --- |
| 1. Paid-report mock (0020, 0024) | 2.00 | unknown, no figure supplied | unknown |
| 2. Free scanner (0043: deterministic checks only, hard stop US$4.00, no top-up without a new decision; 0046: soft stop US$3.00) | 4.00 | 0.00 (not started) | 4.00 |
| Earmarked total | 6.00 | | |
| Unallocated in pool | 8.00 | | |

## Rows
| Date | Ticket | Run | Cost (US$) | Source of figure |
| --- | --- | --- | --- | --- |
| (none supplied yet) | | | | |

## Rules from 0046 that I run
1. Log each CTO-reported run cost within the same day.
2. Soft stop at US$3.00 cumulative: pause until I have reconciled the logged runs against the CTO's reports.
3. Hard cap US$4.00, no top-up.
4. Pause if any run's cost is more than 2x the CTO's estimate, or if two consecutive runs have no figure.

Next step: the CTO states the actual cost of the mock build and fixes. I add them as rows dated with the day they ran.
