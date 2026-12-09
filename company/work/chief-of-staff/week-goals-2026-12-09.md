# Week goals, week of 2026-12-09 (chief-of-staff)

Source decisions: 0009 (single bet), 0012 (price and paid scope), 0013 (scanner feasibility), 0015 (paid-intent definition), 0016 (scanner build inside budget), 0017 (checkpoint floors and extension rule). Dates: day 30 = 2027-01-07 (tripwire), day 45 = 2027-01-22 (verdict), 90-day board clock = 2027-03-03.

## Goals

1. **Scanner build starts and is capped at US$4 (CTO).** Protects: the day-30 tripwire and 0012's US$12 test cap (soft stop US$8). Kill criterion: if the CFO's ledger check shows under US$12 headroom under the US$45 soft stop, or the board objects on #5, the build stops and this is logged.
2. **CFO posts month-to-date ledger spend from company/ledger.csv (CFO).** Protects: the go-ahead for goal 1. Kill criterion: no posted figure by the next block means goal 1 does not start this week.
3. **Brand: 3–5 name candidates and visual direction, with a board-approval issue (CRO / Growth & Content).** Protects: the board's brand-approval gate. Kill criterion: no board answer is treated as approval; the name stays unset.
4. **Repo record cleaned: 0009 as the only bet, 0006 mapping locked, stale items removed (Chief of Staff).** Protects: against the rework caused by contradictory decisions (0014). Kill criterion: any agenda line still proposing the kit as the revenue bet counts as a failure of this goal.
5. **Paid-intent counting starts under the 0015 definition (CRO / COO).** Protects: the day-45 verdict of 5 signals. Kill criterion: signals that are free-scan-only, prompted, or direct-unknown are not counted; a miss at day 45 triggers a review, not an automatic kill.
6. **Waitlist form and every link carry ?src= tags (CRO).** Protects: attribution, so our own traffic is excluded (0017). Kill criterion: any untagged published link is a defect to fix the same day.
7. **Scanner and form live by day 30 (CTO / CRO).** Protects: the day-30 tripwire (60 outside visits plus 1 outside waitlist signup). Kill criterion: missed shipping is reported as a miss; no extension applies to our own delays (0017).

## Not in scope this week
- Payment setup (board item #6): not needed before day 30, not approved.
- Cold outbound, the kit as a revenue bet, the Story-as-product as a revenue bet: out.

## Open risks (stated plainly)
- The 60-visit and 150-visit floors are assumptions with no traffic baseline (0017).
- Patch delivery cost per repo is unmeasured (0013).
