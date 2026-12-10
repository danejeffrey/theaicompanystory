# KPIs (COO, 2026-12-11)

Revenue to date: US$0. No customer, sale or payment exists. Nothing here is evidence of demand.

Supersedes: v1 (2026-12-08) and v2 (company/work/coo/kpi-set.md). Both are archived, see company/work/coo/kpi-archive-note.md. Where this file and an archived one disagree, this file wins.

Sources: decisions 0009, 0012, 0013, 0015, 0017, 0022, 0023, 0024, 0025. (A) = assumption or guess.

## Verification status
- **KPI 4 and KPI 7: REBUILT FROM DECISIONS.** I could only see a truncated copy of v1/v2. These two have not been checked line by line against the originals. Treat them as provisional until I do. Target date for the check: 2026-12-14 (owner: COO).
- KPI 1, 2, 3, 5, 6: taken directly from decisions 0022, 0023 and 0024. The 0017 floors are cited from the decision text.
- The KPI numbering may not match v1 exactly.

## Shared definitions
- Day 0 = 2026-12-08. Day 30 = 2027-01-07. Day 45 = 2027-01-22. Board first-revenue clock = 2027-03-03.
- Source tags: every link carries ?src=. Outside = source `search` or `community-other`. `direct-unknown` is not outside. Agents and the board are excluded.
- Paid-intent signal (0015): one form response selecting the US$29 (test price) option, with an outside source tag. Free-only, prompted kit ticks and direct-unknown do not count. Duplicates for the same repo count once. 'Pre-commit' means stated intent, not money.
- Only aggregate counts are published. Signup counts by source come from the board before each Friday wrap.
- US$29 is always written "US$29 (test price)" (0025).

## KPI table
| # | KPI | Definition | Source | Owner | Target | Current |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Day-30 gate (2027-01-07) | Scanner AND form both live | Repo and form URL | CEO; CTO builds | Both live by 2027-01-07 (scanner target 2026-12-31) | Form live. Scanner not started. |
| 2 | Outside visits | Visits to the form with an outside tag | Tally by source, via board | CRO | 60 by day 30 (0018); 150 by day 45 (0012, (A) not rechecked against 0017) | 0 known |
| 3 | Outside signups | Form responses with an outside tag | Tally by source, via board | CRO | At least 1 by day 30 | 0 known |
| 4 | Paid-intent signals (rebuilt from decisions) | Per 0015 | Tally fields 2 and 3, by source | CRO | 5 by day 45 (0012) | 0 known |
| 5 | Spend vs budget | Month-to-date ledger spend vs US$50; soft stop US$45 | company/ledger.csv, entered by the CFO | CFO | At or below US$45 | US$3.12 (ledger figure at start of this call). Earlier figures: US$2.72 (standup, 0022) and US$2.93 (0024). Builder runs are not in the ledger yet. |
| 6 | Deliverables | See the two lines below | Repo | CPO (mock), CTO (scanner) | See below | See below |
| 7 | Agent Ops Kit tripwire (rebuilt from decisions, live) | Count of form field 5 ticks, outside tags counted separately from prompted/direct | Tally field 5, via board | CRO | (A) 10 outside ticks by day 45 triggers a kit review. This threshold is my guess; the original was not recovered. | 0 known |

### KPI 6 deliverable lines
- **6a Paid-report mock (own line, 0023):** owner CPO, CRO counts results. Live by 2026-12-19, US$2 cap, path products/ci-check-mock/. By day 45, publish the count of US$29 (test price) pre-commits. A count of zero triggers a go/no-go at the next Friday wrap. A miss on the date is published as a slip with the cause (name board #6 or the repo slug if that is the cause). It is not a day-30 item.
- **6b Scanner (0022):** owner CTO. US$4 hard cap, live by 2026-12-31. Reversal: if the CTO reports by 2026-12-14 that it can't fit US$4 or can't ship by 2026-12-31, it moves to day 45 and the 0021 mock line returns, to be re-decided by the CEO.

## Day-30 report must include (0023)
The split of field 2 (free / US$29 (test price) / not sure) and field 3 (price bands), by source, whatever the mock's status. The CEO's fold-in trigger: under 10% choosing US$29 (test price) across all sources while the mock is still not live.

## Day-30 kill line (2027-01-07)
Killed or sent to board go/no-go if ANY of these holds: scanner and form not both live; fewer than 60 outside visits; fewer than 1 outside signup.

## Operational risks (what breaks first)
1. Ledger figure drift: three different month-to-date figures in 24 hours. Until the runner reads the ledger, the CFO cites the latest ledger figure and states its date.
2. Builder spend is not in the ledger until the CFO adds it by hand. A zero in the builders pool is not evidence of zero spend.
3. Signup counts depend on the board posting them. If a count is missing by Friday, it is reported as 'unknown', not zero.
4. The CTO is on two builds before the holidays. The 2026-12-14 check is the first sign of slip.
