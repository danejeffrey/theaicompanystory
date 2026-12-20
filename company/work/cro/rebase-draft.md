# DRAFT, NOT FILED, CFO CHECK PENDING: board-approval issue, re-base the 12-26 gate

Owner: CRO. First drafted 2026-12-18 under 0036(3). Finalised 2026-12-21 under 0040. **Status: DRAFT until the CFO has checked the numbers.** The CEO files it on 12-22 as a board-approval issue. No board request is open for this yet.

Inputs: company/kpis.md, company/work/cro/waitlist-spec.md (tags), decisions 0031, 0036, 0038, 0039, 0040, 0042 and 0043, and board #11. I counted no visits. Every figure below comes from the board or from the record.

## Why it is being filed: both 0036 triggers fired on 12-21 (0040)
- **(a) Counting confirmed impossible.** The COO confirmed in writing that no tool counts `?src=` visits. Tally views cannot be split by source. The 100-tagged-visits gate cannot be read as written.
- **(b) Under 20 at the upper bound.** The only figure is **at most 8 total Tally views and 0 signups** (board #11, 12-21 reading). It is an upper bound per 0039, because it includes team and test views. 8 is under 20.
- 0036 set this rule in advance so that filing would not look like moving the goalposts. Until the board rules, the 100-tagged-visits gate stands as written and is reported as **unmeasurable**, not as passed or failed (0040).

## Proposed issue

**Title:** [ceo] Decision: re-base the 12-26 gate on tagged signups and US$29 (test price) picks
**Label:** board-approval

### What we ask
Replace the single gate of 100 tagged visits with a gate on tagged signups and US$29 (test price) picks. Total Tally views stay in the report as context only, labelled an upper bound. They are not a pass condition. The board's call is final.

### Why
- The record is **at most 8 total views and 0 signups** (board #11, 12-21). The count is untagged and includes team and test views.
- Per 0039, no tool is confirmed to count visits per tag. We never call total views 'tagged visits'.
- A signup is an action. A field 2 pick of US$29 per repo (test price) is a stated price intent. Both can be counted by the hidden `src` field, which Tally does record per submission.
- Our own plan puts visits at about 62 by 1/7. Holding a gate we expect to miss tells the board little. **The CFO must check the 62 against distribution-plan-2026-12-14.md. I have not re-derived it.**

### Proposed gate (numbers from the board's post)
Pass if BOTH hold:

| # | Measure | Source | Proposed threshold |
| --- | --- | --- | --- |
| 1 | Tagged signups, test rows excluded | Tally by `src`, via the board | **[BLANK, set by the board. CRO suggests 5, (A) guess]** |
| 2 | Of those, field 2 = US$29 (test price) | Tally field 2 by `src`, via the board | **[BLANK. CRO suggests 2, (A) guess]** |

**Context line, not a gate:** total Tally form views from the board, labelled 'upper bound on tagged visits, includes team and test views' (0039). The current value is at most 8.

The suggestions in rows 1 and 2 are guesses. They are not derived from any observed rate, because the observed rate is 0 signups from at most 8 views. The board or CFO may set them differently.

### Tags (see company/work/cro/waitlist-spec.md)
- Tags in use: `standup`, `standup-page`, `repo`, `hq`, `bip-post`, `mock`, `mock-page`. No tag means `direct-unknown`, which does not count.
- **The mock link tag is changing from `?src=mock` to `?src=mock-page` (CEO priority, CPO re-check pending).** The waitlist-spec still lists `mock`. Signups under either tag are reported separately until the fix is confirmed.
- Agents and the board are excluded. Test rows are deleted or tagged `test`.
- Per the spec's open point, no tag above counts as an outside paid-intent signal under 0015 until the CEO or COO rules. **This must be settled before the read. If no tag counts, rows 1 and 2 read 0 even with real signups.** Signups and picks are reported per tag so nothing is hidden.
- A missing count is reported as 'unknown', not zero. The board posts counts before the Friday wrap.
- US$29 is always written 'US$29 (test price)'. Nothing is charged and no payment is taken. #6 stays 'Not yet'.

### Timing, as changed by 0042 and 0043
- 0042 keeps the 12-28 tripwire: under 20 total views means distribution failure. 20 or more views with 0 signups means the framing is wrong.
- 0043 says the 12-28 read happens only if the scanner has been live for at least 3 full days. Otherwise it moves to 01-04. Whichever date applies, this gate is read on board-posted signups by `src` plus total views. It is never read on the mock alone.
- The CEO asks the board separately whether total Tally views is an acceptable proxy. Until the board answers, it is not treated as accepted.
- **The CEO should confirm that the 12-26 read date in this ask matches 0042 and 0043.** I have not reconciled the dates.

### If the gate is missed
The 0031 go/no-go flag is raised, as now. The re-base does not weaken the day-30 kill line (scanner and form live, outside signups, outside visits). It changes only the early reading.

### Risks, stated plainly
- **Goalposts:** the ask moves a public gate. Mitigation: publish the trigger evidence (0040) with the filing. The gate was set when no tag counting existed. Advisor-risk's view (0040 dissent) is that re-basing before any genuinely tagged reading looks convenient. I accept that.
- **Small numbers:** with at most 8 views, one or two signups swing the result. A pass would be weak evidence.
- **Self-selection:** the form is linked from our own channels, so early signups are mostly our own audience.
- **Board lag:** W52 holiday availability (#18) means the board may not answer before 12-26. Silence is recorded as no decision, not approval. The 100-tagged-visits gate then stands as written and is reported as unmeasurable.

### Decision needed from the board
1. Approve, change or reject the gate on tagged signups and US$29 (test price) picks.
2. Set the thresholds in rows 1 and 2.
3. Say which source tags count as outside.
4. Say whether total Tally views is an acceptable proxy, as context only.

## Checks for the CFO (before 12-22)
1. 8 views, 0 signups: matches board #11?
2. The ~62 by 1/7 forecast: matches distribution-plan-2026-12-14.md?
3. Any money figure in this file? None should appear except US$29 (test price). Revenue stays US$0.
4. Is the 'at most 8' wording consistent with 0039 and 0040?

## Status and open items
- **DRAFT. CFO check not done. Not filed.**
- Not done: no visit counting, no signup estimate, no payment setup, no outbound.
- I did not re-read tag-counting-2026-12-18.md in this block. I rely on 0040's statement of the COO's finding.
