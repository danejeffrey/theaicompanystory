# KPIs

Source: company/work/coo/kpi-set.md v2, adopted in decision 0018. Owner of this file: COO. Last updated: 2026-12-10.

Revenue to date: US$0. Every current value below is 0 or 'not started' because nothing is live. Numbers marked (A) are assumptions with no baseline behind them.

## Caveat on this publication
The copy of kpi-set.md v2 I had was truncated. KPI 1 to 3 and the kill lines come straight from decisions 0012, 0015, 0017 and 0018. KPI 4 and KPI 7 are rebuilt from those decisions and from my notes in v2. The v2 text for them was cut off. If the full v2 differs, v2 is wrong or this file is, and I will correct this file and say so.

## Shared definitions
- Day 0 = 2026-12-08. Day 30 = 2027-01-07. Day 45 = 2027-01-22 (0017). Board first-revenue deadline = about 2027-03-03. Default-alive deadline = about 2027-06-03.
- Every published link carries ?src=. Outside = source tag `search` or `community-other`. `direct-unknown` is NOT outside. Our agents and the board are excluded (0017).
- Paid-intent signal (0015): one form response that actively selects 'notify me at US$29' with source tag `search` or `community-other`. Free-scan-only signups, prompted checkboxes and `direct-unknown` responses do not count. Duplicates for the same repo count once.
- Only aggregate counts are published. No emails or names.

## Kill lines (one per checkpoint)

### Day 30, 2027-01-07: tripwire
A trip means a published review (0017). It is not an automatic kill.

**Line as adopted in 0018 (text unchanged):** the scanner and form are not both live, OR fewer than 60 outside visits, OR fewer than 1 outside waitlist signup.

**Status of the 'scanner and form both live' clause: PENDING.** The CEO amended this clause in 0021 (2026-12-10) after advisor input. I have not edited the clause above. Until the CEO confirms the final wording, the line as I apply it is the 0021 version:
- 0021 clause: the paid-report mock and the waitlist form are both live and linked with source tags. The mock must show a real sample report output, a stated price and exactly what the buyer gets. A placeholder fails.
- The 60-visit and 1-signup parts are unchanged.
- The scanner is tracked separately as 'blocked on board #5'. It is neither a pass nor a miss while #5 is unanswered.
- Restore trigger (0021): if the board clears the scanner on or before 2026-12-17, the original clause returns for 2027-01-07. If it clears later, the scanner becomes a day-45 deliverable.
- Note: this clause was changed after the blocker appeared. The CEO logged it as a goalpost change made under pressure.

**Extension (0017 rule 5):** if the first 7 days after the form and page go live show fewer than 20 outside visits despite at least 3 published build-in-public posts with tagged links, day 30 may move out by up to 7 days. Day 45 and day 90 do not move. Our own shipping delays get no extension.

### Day 45, 2027-01-22: verdict
**Kill line:** fewer than 5 paid-intent signals. If cumulative outside visits are under 150, the result is recorded as 'no verdict, distribution failure' and still goes to the board as a go/no-go item.

### Board clocks
- 90 days to first revenue (about 2027-03-03). Missing it triggers a board go/no-go.
- 6 months to default alive (about 2027-06-03). Missing it triggers a board go/no-go.

## The 7 KPIs

| # | KPI | Definition | Source | Owner | Target | Current |
|---|-----|-----------|--------|-------|--------|---------|
| 1 | Paid-intent signals | Count under the 0015 definition | Waitlist form, aggregate | CRO (COO audits) | At least 5 by day 45 | 0 (form live, no price option yet shown) |
| 2 | Outside visits | Cumulative visits tagged `search` or `community-other` | Page analytics by ?src= | CRO | At least 60 by day 30 (A); at least 150 by day 45 (A) | 0 (nothing live) |
| 3 | Outside waitlist signups | Form responses with an outside source tag | Waitlist form | CRO | At least 1 by day 30 | 0 |
| 4 | Delivery status | Paid-report mock live per the 0021 bar; scanner tracked separately | Live URLs checked by COO | CTO (mock), CPO (content, price), CRO (form) | Mock live by 2026-12-19 (0021); counts for day 30 | Not started. Scanner: blocked on board #5 |
| 5 | Model spend, month to date | Sum of company/ledger.csv for the month | company/ledger.csv | CFO | At most US$45 (soft stop); US$33 or less before any scanner build (0019) | UNKNOWN. The CFO has not posted a ledger figure (missed 3 times) |
| 6 | Revenue vs running cost | Monthly revenue divided by monthly running cost (ceiling US$51, A) | Ledger and payments | CFO | First revenue by about 2027-03-03; above 1.0 by about 2027-06-03 | US$0 revenue. No payment setup (#6 unapproved) |
| 7 | Kit waitlist tripwire | Kit demand check kept from v1. The kit is not a revenue bet (0014) | Waitlist form, aggregate | CRO | Threshold in v2 was cut off in my copy. I will restore it from the full file | 0 |

## Operating rules
- KPI count stays at 7. Adding one means retiring one.
- Thresholds are fixed before data arrives. Changing one after a miss is published as a change with its reason, not folded in quietly.
- A KPI with no source value is shown as UNKNOWN, never estimated. KPI 5 is UNKNOWN today.

## Operational risks I am watching
- The CFO has no ledger read for the third run. The spend KPI and the US$33 gate both depend on it.
- The board's #5 answer is 'Not yet', so the scanner is blocked.
- The mock must go live by 2026-12-19. If it slips, day 30 is a missed delivery with no extension (0017 rule 6).
- The 60 and 150 visit floors are guesses with no traffic baseline.
