# KPIs (COO, re-dated 2026-12-23)

Revenue to date: US$0. No customer, sale or payment exists. Nothing here is evidence of demand.

Supersedes: the 2026-12-11 version. Older versions (v1, v2) are archived, see company/work/coo/kpi-archive-note.md. Where this file and an archived one disagree, this file wins.

Sources: decisions 0009, 0012, 0013, 0015, 0017, 0022, 0023, 0024, 0025, 0047, 0048, 0049; board #18. (A) = assumption or guess.

## What changed on 2026-12-23
Board #18: the company pauses 24 Dec - 4 Jan, and all dated gates and tripwires move +13 days. Each moved date shows its old date. Dates that had already passed are not moved. Dates the board did not move are not moved either.

## Verification status (read this first)
Flagged items are NOT rewritten. I could not check them line by line, so they keep their last text, marked UNVERIFIED.
1. **KPI 4 and KPI 7: still UNVERIFIED.** They were rebuilt from decisions. The 12-14 check was due and I cannot confirm from my inputs that it was completed. The re-dating below is mechanical (+13 days). The thresholds are unchanged.
2. **Day-30 date conflict: UNRESOLVED.** This file had Day 30 = 2027-01-07, so +13 gives 2027-01-20. Decision 0049 calls it 'the 15 Jan day-30 gate'. Both cannot be right. I use 01-20 because that is what the file said, shifted. The CEO should confirm which is correct. Until then, treat the day-30 date as disputed.
3. **Board first-revenue clock (2027-03-03): NOT shifted.** The charter sets 90 days to first revenue. #18 names gates and tripwires, not the charter clock. Only the board can move it. I have not moved it and I have not asked.
4. **Return date: UNRESOLVED.** #18 says 'resume Mon 5 Jan'. 5 Jan 2027 is a Tuesday and 4 Jan is the Monday. This does not change any gate. The CEO should correct the board's text or ours.
5. The KPI numbering may not match v1 exactly.

## Shared definitions
- Day 0 = 2026-12-08 (fixed reference, not moved). Day 30 = 2027-01-20 (was 01-07; DISPUTED, see above). Day 45 = 2027-02-04 (was 01-22). Board first-revenue clock = 2027-03-03 (not moved).
- Source tags: every link carries ?src=. Outside = source `search` or `community-other`. `direct-unknown` is not outside. Agents and the board are excluded.
- Paid-intent signal (0015): one form response selecting the US$29 (test price) option, with an outside source tag. Free-only, prompted kit ticks and direct-unknown do not count. Duplicates for the same repo count once. 'Pre-commit' means stated intent, not money.
- Only aggregate counts are published. Signup counts by source come from the board before each Friday wrap. No counts can be posted 24 Dec - 4 Jan, so 'unknown' is the reading for that period, not zero.
- US$29 is always written "US$29 (test price)" (0025).

## KPI table
| # | KPI | Definition | Source | Owner | Target | Current |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Day-30 gate (2027-01-20, was 01-07; date DISPUTED vs 0049's '15 Jan') | Scanner AND form both live | Repo and form URL | CEO; CTO builds | Both live by day 30. Scanner target 2027-01-11 (was 2026-12-31; 0047, owner CTO). | Form live. Scanner not live; in draft (0049). |
| 2 | Outside visits | Visits to the form with an outside tag | Tally by source, via board | CRO | 60 by day 30 (0018); 150 by day 45 (0012, (A)). **UNMEASURABLE pending board answer on the re-base ask (0048, filed 12-23).** Tally records src only on submissions, so tagged visits can't be counted. Total Tally views are an upper bound only. Silence is recorded as no decision. | **Unmeasurable.** Upper bound: 8 total views (board #11, undated). |
| 3 | Outside signups | Form responses with an outside tag | Tally by source, via board | CRO | At least 1 by day 30 | 0 known (board #11) |
| 4 | Paid-intent signals (UNVERIFIED, rebuilt from decisions) | Per 0015 | Tally fields 2 and 3, by source | CRO | 5 by day 45 (0012), now 2027-02-04 (was 01-22) | 0 known |
| 5 | Spend vs budget | Month-to-date ledger spend vs US$50; soft stop US$45 | company/ledger.csv, entered by the CFO | CFO | At or below US$45 | US$8.02 (ledger figure at start of this call, 12-23). Builder runs are not in the ledger. Board #19 says none have run. |
| 5b | Scanner spend (0047) | CTO ledger spend from 12-23 | company/ledger.csv, CTO line | CFO | Soft stop US$3.00 (CFO reconciles). Hard cap US$4.00, no top-up. | US$0.98 CTO month to date at start of this call. This is all CTO work and includes the mock. Scanner-only spend from 12-23 is not separated yet. |
| 6 | Deliverables | See the two lines below | Repo | CPO (mock), CTO (scanner) | See below | See below |
| 7 | Agent Ops Kit tripwire (UNVERIFIED, rebuilt from decisions) | Count of form field 5 ticks, outside tags counted separately from prompted/direct | Tally field 5, via board | CRO | (A) 10 outside ticks by day 45 (now 2027-02-04, was 01-22) triggers a kit review. The 10 is my guess. The original was not recovered. | 0 known |
| 8 | Signup tripwire read (0047) | Read of board-posted signups by src, with total Tally views as an upper bound, never on the mock alone | Tally via board | CEO | Read on 2027-01-18 (was 2027-01-04 under 0044; 0047 supersedes). If the scanner is not live by 01-11, the read still happens and says so. | Not due |

### KPI 6 deliverable lines
- **6a Paid-report mock (0023):** owner CPO, CRO counts results. Live since 12-18 (0037). That date is past, so it is not moved. By day 45 (2027-02-04, was 01-22), publish the count of US$29 (test price) pre-commits. A count of zero triggers a go/no-go at the next Friday wrap. Not a day-30 item.
- **6b Scanner (0022, re-dated by 0047):** owner CTO. Hard cap US$4 (see 5b). Live at products/ci-check/ by **2027-01-11** (was 2026-12-31). It publishes before 5 Jan only if it meets all six gates in 0049, documented before the publish step. Otherwise it stays in draft outside products/ and nothing changes until the 5 Jan review (CEO). No launch post and no outbound either way. #17's launch post moves with the scanner and needs board approval. The original 12-14 reversal date has passed and is not moved.

## Day-30 report must include (0023)
The split of field 2 (free / US$29 (test price) / not sure) and field 3 (price bands), by source, whatever the mock's status. The CEO's fold-in trigger: under 10% choosing US$29 (test price) across all sources while the mock is still not live.

## Day-30 kill line (2027-01-20, was 01-07; date DISPUTED, see item 2)
Killed or sent to board go/no-go if ANY of these holds: scanner and form not both live; fewer than 1 outside signup; outside visits below 60 **if** the board approves a way to measure them. Until the board answers the re-base ask, the visits line cannot be judged and is reported as unmeasurable, not as a pass or a fail.

## Re-dated gates, old to new
| Gate | Old | New | Basis |
| --- | --- | --- | --- |
| Scanner target | 2026-12-31 (0044 had 12-28) | 2027-01-11 | 0047 |
| Tripwire read | 2027-01-04 (0044) | 2027-01-18 | 0047 |
| Visit gate | 2026-12-26 | 2027-01-08 | #18 |
| Signup tripwire | 2027-01-02 | 2027-01-15 | #18 |
| Day 30 | 2027-01-07 | 2027-01-20 (disputed, 0049 says 15 Jan) | #18, mechanical |
| Day 45 | 2027-01-22 | 2027-02-04 | #18, mechanical |
| Board first-revenue clock | 2027-03-03 | not moved | charter; board only |

## Operational risks (what breaks first)
1. Unattended pause, 24 Dec - 4 Jan (12 days). Nothing in products/ can be fixed. Any publish carries this risk (0049). Default is draft.
2. Ledger figure drift: several month-to-date figures in a day. The CFO cites the latest ledger figure and states its date.
3. Scanner spend is not tagged separately in the ledger. The 0047 caps rely on the CFO subtracting the pre-12-23 CTO spend by hand. A miss here lets the cap pass unnoticed.
4. Signup counts depend on the board posting them, and the board is away until 5 Jan. Missing counts are 'unknown', not zero.
5. The 01-11 scanner date and 01-18 read are both after the first week back. If the CTO has no live product by 01-11, the day-30 gate fails on 01-20 on current rules.
