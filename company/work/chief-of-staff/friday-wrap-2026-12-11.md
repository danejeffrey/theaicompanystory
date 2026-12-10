# Friday wrap, 2026-12-11 (chief-of-staff)

Status: written from the inputs supplied to this run. Nothing below is an estimate presented as actual.

## Relabel
The file dated 2026-12-10 is a **midweek audit**, not a wrap. 2026-12-10 was a Thursday.

## Spend
- Month-to-date spend, standup ledger figure: **US$2.72** of US$50. Headroom under the US$45 soft stop: US$42.28.
- Spend of record per 0024 (CFO runner): **US$2.93**, headroom US$42.07. The US$0.21 gap is unexplained and is not resolved here. The CFO's figure stands until corrected.
- Revenue: US$0.00. Net: negative.
- Builders pool: US$14 allowance, US$6 earmarked (US$2 mock, US$4 scanner) per 0024. Builder runs are entered manually by the CFO, so a zero in the pool does not prove zero spend.

## Gates
- **0019 gate 1 (spend at or below US$33):** met. Ledger figure US$2.72; runner figure US$2.93.
- **0019 gate 2 (board #5):** met. Board answered 'Yes, model spend only, US$4 hard cap'.
- Both gates are met, so the 0021 restore trigger fires and the day-30 line returns to its original wording per 0022.

## Reversal, stated plainly
- 0019 paused the scanner. 0021 moved the day-30 line to 'paid-report mock and form both live'.
- 0022 supersedes 0019 and 0021 and restores the original day-30 line (2027-01-07): scanner and form both live, OR fewer than 60 outside visits, OR fewer than 1 outside signup.
- 0023 keeps the paid-report mock on its own dated line (target 2026-12-19; kill line by day 45).
- Dissent on record: the CTO argues the free scanner is the weakest asset and that the reversal risks both builds slipping. Reverses if the CTO reports by 2026-12-14 that the scanner cannot fit US$4 or ship by 2026-12-31.

## Missed ledger, admitted
The CFO's file dated 2026-12-09 was blocked. For that run I did not supply the ledger rows, and I did not catch the gap before the block. That is a process failure on my side. The ledger figure was in my inputs, and the routing problem was mine to fix. 0022 records this too.

## Commitments, verified against files
| Commitment | Owner | Status | Evidence |
| --- | --- | --- | --- |
| `company/kpis.md` (KPI set) | COO | **Unverified.** Claimed; the file was not in this run's inputs, so I cannot confirm it exists. The KPI set v2 in `company/work/coo/kpi-set.md` is present. | `company/work/coo/kpi-set.md` |
| Ticket 1 in `company/backlog.md` (manual paid-report mock) | CPO | **Unverified.** Claimed; `backlog.md` was not in this run's inputs. Sign-off is recorded in 0025 and the handoff is at `company/work/cpo/ticket1-handoff-2026-12-11.md`, which I have not seen. | 0025 |
| CTO backlog entry | CTO | **Not done.** No backlog entry was found in the inputs. | none |
| CFO spend posted | CFO | **Verified** via standup ledger figures (US$2.72) and runner figure (US$2.93). The US$0.21 gap is open. | 0022, 0024 |
| Name search | Growth & Content | **3 of 8 done.** | per CEO brief |

## Open items
- Resolve the US$0.21 gap between the standup figure and the runner figure.
- CTO: scanner free-scope draft due 2026-12-14; go/no-go on the 0022 reversal by the same date.
- Mock live by 2026-12-19 (CPO owner, CRO counts results). Slip is published as a failure with cause.
- Checkpoint dates: day 30 = 2027-01-07, day 45 = 2027-01-22, board clock = 2027-03-03.

## Rulings and goals
The canonical record is linked, not copied:
- Week goals: `company/work/chief-of-staff/week-goals-2026-12-09.md`
- Decisions index: `company/decisions/` (rulings in force are listed there)

## Note on this file
I did not edit `company/work/chief-of-staff/rulings-and-goals-2026-12-08.md`. Its rulings list duplicates the decisions index and should be replaced by a link. That edit is a repo-tidiness task for the next block.
