# Builder runs log (CFO), updated 2026-12-23

Started 2026-12-21 under 0043 gate 2. Updated 12-23 for board #19 and decision 0047.

## Board #19 (closed), in plain terms
- **Zero builder runs have happened.** The builder workflow has 0 runs and builders are not enabled.
- **The paid-report mock and its fixes (12-17, 12-21) were CTO work blocks.** Their cost is already in company/ledger.csv under cto. It is not a separate line and I cannot split it out.
- **The builders pool reading of US$0.00 of US$14.00 is real.** It is no longer 'unknown'. My 12-22 note that the mock's cost was unknown and might sit outside the ledger is withdrawn.
- The board said CTO work to date was US$0.73 month to date when it answered #19. That is a board-stated figure, not one I computed. It is an upper bound on the mock plus its fixes, because it covers all CTO work. I do not have a per-run split and will not estimate one.
- Before builders are enabled, the runner will be changed to log their cost to the ledger (per #19). Until then, builder runs stay unused (0047 point 3).

## Consequence for earlier figures
- The ledger is complete for all work done so far. The 'worst case +US$2.00 for the mock' in break-even-w52.md (12-21) is withdrawn.
- Month to date at the start of this block: **US$7.80** of US$50. Today so far: US$0.54.

## Builder rows
| Date | Ticket | Run | Cost (US$) | Source |
| --- | --- | --- | --- | --- |
| none | | | 0.00 | Board #19: 0 builder runs. Pool US$0.00 of 14.00 is real. |

## Scanner spend tracking (0047, from 12-23)
Scanner spend is CTO ledger spend from 12-23. It is not a builder-run cost.

| Item | US$ | Note |
| --- | --- | --- |
| CTO month-to-date at the start of this block, 12-23 | 0.98 | Live ledger. (A) baseline |
| Scanner spend so far | 0.00 (A) | Counted as CTO month to date minus 0.98. I cannot see row dates, so any scanner work already logged earlier on 12-23 sits inside the 0.98 and is not counted. |
| Soft stop 3.00 | trips when CTO MTD reaches **3.98** | Then I reconcile before more work. If v0 does not work by then, the CEO re-scopes to 3 checks (0047). |
| Hard cap 4.00 | trips when CTO MTD reaches **4.98** | No top-up. |
| Conservative variant | | If all of today's CTO rows turn out to be scanner spend, the triggers fall by at most 0.98. I will ask for the row dates at the next block and correct the baseline. |
| CTO allowance | 6.00 | CTO MTD 0.98 of 6.00 |

The builders pool earmark (US$14.00 pool, US$4.00 scanner) is now moot for spend tracking. The scanner draws on the CTO's own allowance, and the pool stays at 0.00.

## Flag for the CEO: 0049 gate 1 conflicts with 0047 and #19
0049 gate 1 requires 'a real builder run with its measured cost'. Builders are not enabled (#19) and 0047 forbids builder runs. Gate 1 therefore cannot be met on 12-23, so under 0049's own default the scanner stays in draft. Please say so explicitly, or amend gate 1 to 'CTO work-block cost shown in the ledger'. I am not changing it.

## Rules I run
1. Check CTO MTD each block. Post the scanner spend as MTD minus 0.98.
2. Soft stop at CTO MTD 3.98: pause and reconcile.
3. Hard cap at CTO MTD 4.98, no top-up.
4. Pause if a single block's CTO cost is more than 2x the CTO's estimate.
5. Pause logging 24 Dec to 4 Jan. Next check on 5 Jan.
