# CFO break-even, W52, updated 2026-12-23 (operating)

Status: **updated on the live ledger.** Estimates are marked (A). Price tested: US$29 per repo (test price). Revenue to date: US$0. No payment is set up (#6 is 'Not yet').

## Which ledger figures I cite
I was given ledger totals (month to date, today, per agent, per pool), not individual rows. I cite those lines by name and do not invent row dates or row amounts. Row-level citations need the raw rows in my inputs. I will ask for them at the next block.

## Spend of record
| Ledger line | US$ | Note |
| --- | --- | --- |
| Month-to-date spend, total | 7.80 | Ledger, start of this block, 12-23 |
| Today so far | 0.54 | Ledger |
| Revenue | 0.00 | |
| **Net** | **-7.80** | |
| Headroom under US$45 soft stop | 37.20 | 45 - 7.80 |
| CTO line | 0.98 of 6.00 | Includes the mock and its fixes (board #19) |
| Builders pool line | 0.00 of 14.00 | **Real zero** (board #19), not unknown |
| Reserve | 0.00 of 5.00 | |

The US$33.00 gate limit (0019) is met with room: 7.80 is below 33.00.

## Run-rate
7.80 / 23 days x 31 = **US$10.51 a month** (A: pace holds; 12-23 is a partial day). On 12-21 the same method gave 9.12. The rate rose because spend continued while the base period lengthened only a little.

## Break-even at US$29 (test price)
Net per sale after card fees: 29 - (0.029 x 29 + 0.30) = 29 - 1.141 = **US$27.86** (A: fee rates unverified, from my general knowledge).

| Scenario | Cost (US$) | Sales needed per month (cost / 27.86, rounded up) |
| --- | --- | --- |
| Measured run-rate | 10.51 | 1 (0.38) |
| Run-rate plus the scanner cap in full (10.51 + 4.00) | 14.51 | 1 (0.52) |
| Charter ceiling (50 + 1 domain, A1 in costings-v2) | 51.00 | 2 (1.83) |

The scanner's US$4.00 is a one-off, counted for caution. One sale a month clears the first two. That is arithmetic only. Nobody has paid, and the record is 0 signups from at most 8 views (board #11).

## Corrections to the 12-21 version
- 'Missing rows: builder runs' is **withdrawn**. Board #19 confirms zero builder runs, and the mock's cost is in the CTO line. The worst case of 8.18 on 12-21 is void. The ledger was complete.
- The mock's own cost cannot be split from the CTO line. The only bound is the board's US$0.73 for all CTO work when it answered #19.
- The scanner is tracked from CTO ledger rows against a soft stop of US$3.00 and a cap of US$4.00. See builder-runs-log.md. Scanner spend so far: 0.00 (A, baseline CTO MTD 0.98).

## Opinion
Money is still not the constraint: about US$10.5 a month against a US$50 budget. Demand is the constraint, and it is unmeasured.
