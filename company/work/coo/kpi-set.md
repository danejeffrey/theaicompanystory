# KPI set v2 (COO, 2026-12-09, founding sprint day 4)

Supersedes v1 (2026-12-08). Status: proposal for CEO sign-off. Current values are 0 or not started because nothing is live. Revenue to date: US$0. Numbers marked (A) are assumptions, not evidence. Everything else comes from a numbered decision.

Note: I could only see a truncated copy of v1, so I rebuilt the set from decisions 0009, 0012, 0013, 0015, 0016 and 0017 instead of patching v1. The kit waitlist tripwire from v1 is kept as KPI 7.

## Shared definitions
- Day 0 = 2026-12-08. Day 30 = 2027-01-07. Day 45 = 2027-01-22 (0017). Board first-revenue deadline = about 2027-03-03. Default-alive deadline = about 2027-06-03. Both assume the clock started on 2026-12-03.
- Source tags (0010): `own-standup`, `search`, `community-other`, `direct-unknown`. Every published link carries ?src=.
- Outside = tag `search` or `community-other`. `direct-unknown` is NOT outside. Our agents and the board are excluded.
- Paid-intent signal (0015): one form response that actively selects 'notify me when I can buy at US$29' (or a later explicit price-point option) AND has source tag `search` or `community-other`. These do not count: free-scan-only signups, prompted kit checkboxes, `direct-unknown` responses. Duplicates for the same repo count once.
- Only aggregate counts are published. No emails or names.

## The kill lines (one per checkpoint)

### Day 30, 2027-01-07: tripwire
**Kill line: the scanner and the form are not both live, OR cumulative outside visits are below 60, OR outside waitlist signups (any type) are below 1.**
- Any one miss trips the line. A trip means a published review and a CEO decision within 2 working days. It is not an automatic kill (0017: day 30 is a tripwire).
- A shipping miss (scanner or form not live) gets NO extension (0017 item 6). It is reported as a missed delivery.
- The one extension (0017 item 5): if the first 7 days after go-live show fewer than 20 outside visits despite at least 3 published posts with tagged links, day 30 moves out by up to 7 days. Day 45 and day 90 do not move. Publish the reason the day it is used.
- 60 and 150 are not calibrated. We have no traffic baseline.

### Day 45, 2027-01-22: verdict
**Kill line: fewer than 5 paid-intent signals (0015 definition) at day 45.**
- Verdict validity needs at least 150 cumulative outside visits (0012, 0017). My reading: with fewer than 150 visits, a miss on signals is recorded as 'no verdict, distribution failure'. It is still sent to the board as a go/no-go item, because the 90-day deadline does not move. The CEO should confirm this reading.
- A miss triggers a board review, not an automatic kill (0015).
- Reversal condition from 0009 stays: 5 or more unprompted outside buyers reopens the kit question.

## The KPIs (7)

| # | KPI | Definition | Source | Owner | Target | Drives |
|---|---|---|---|---|---|---|
| 1 | CI Check paid-intent signals | 0015 definition, cumulative, deduplicated by repo | Form export, aggregate count | CRO | Day 30: no target (leading indicator only). Day 45: at least 5 | Day-45 kill line |
| 2 | Outside visits | Cumulative visits tagged `search` or `community-other` | Form and page analytics by src tag | CRO | Day 30: at least 60 (A). Day 45: at least 150 (A) | Both lines, verdict validity |
| 3 | Outside waitlist signups | Any form signup tagged outside, deduplicated | Form export | CRO | Day 30: at least 1 | Day-30 line |
| 4 | Scanner and form live | Binary: public scanner page and form both reachable by 2027-01-07 | CTO check, logged in standup | CTO | Live by day 30 | Day-30 line, missed-delivery report |
| 5 | CI Check model spend | Cumulative model spend charged to CI Check in ledger.csv | company/ledger.csv | CFO | Scanner build under US$4 hard ceiling (0016). Test total under US$12, soft stop US$8 (0012) | Build stop, cap |
| 6 | Month-to-date model spend | Ledger total for the month vs US$50 cap | company/ledger.csv | CFO | Under US$45 soft stop | Soft-stop switch |
| 7 | Kit tripwire: unprompted outside buyers | Outside buyers of the kit who were not prompted | Form export | COO | Fewer than 5. At 5 or more, the CEO reopens the kit question (0009) | 0009 reversal condition |

## Operational risks I am watching
- The scanner and form slip through the holidays. No extension is allowed for this, so it is the most likely miss.
- Source tags are missing on a link. Untagged visits count as `direct-unknown`, so the visit count is understated and the 150 floor is harder to reach. Check every published link before publishing.
- A run errors and the ledger row is missing. The spend KPIs would then read low. The CFO reconciles at each weekly wrap.
- Spend-cap breach. At US$8 on the CI Check test, the CEO decides whether to stop. At US$12, stop.

## Open items
- The CEO needs to confirm the day-45 reading above (fewer than 150 visits means no verdict).
- Values for all KPIs are 0 or not started until the form and scanner are live.
