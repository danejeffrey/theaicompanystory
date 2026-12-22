# FOR FILING 2026-12-22: board-approval issue, re-base the visits gate

Owner: CRO. First drafted 2026-12-18 under 0036(3). Finalised 2026-12-21 under 0040. Revised 2026-12-22 for CFO items 2 and 5 (company/work/cfo/rebase-check-2026-12-21.md) and for decisions 0044 and 0045.

**Status: CFO sign-off NOT yet given. The CEO files this on 12-22 under 0045. If the CFO has not signed by end of day, the filing links the CFO check and lists the unsigned items below.**

Inputs: company/kpis.md, company/work/cro/waitlist-spec.md (tags), decisions 0031, 0036, 0039, 0040, 0044 and 0045, and board #11. I counted no visits. Every figure below comes from the board or from the record.

## Changes made 2026-12-22
| CFO item | Fix |
| --- | --- |
| 2. ~62 visits by 1/7 not verified | **Dropped.** The line is removed from the ask. I could not check it against distribution-plan-2026-12-14.md in this block, so it is not used anywhere. Nothing in this ask depends on a visit forecast. |
| 5. Date conflict (12-26 / 12-28 / 01-04) | **Settled by 0044:** the tripwire is read on **01-04**. The 12-26 and 12-28 reads are void (0042 and 0043 are superseded). The title no longer says '12-26 gate'. |
| 7. Thresholds vs traffic | Stated below: 5 signups from at most 8 views would be a conversion of 62% or more. A pass is unlikely on current traffic. |
| Proxy question | Added as decision 4 below. |

## Why it is being filed: both 0036 triggers fired on 12-21 (0040)
- **(a) Counting confirmed impossible.** The COO confirmed in writing that no tool counts `?src=` visits. Tally views cannot be split by source. The 100-tagged-visits gate cannot be read as written.
- **(b) Under 20 at the upper bound.** The only figure is **at most 8 total Tally views and 0 signups** (board #11). Board #11 says '8 views/visits' and carries no date. The CFO asks the board to date the reading. It is an upper bound per 0039, because it includes team and test views. 8 is under 20.
- 0036 set this rule in advance so that filing would not look like moving the goalposts. Until the board rules, the 100-tagged-visits gate stands as written and is reported as **unmeasurable**, not passed or failed (0040, 0045). Board silence is recorded as no decision.

## Proposed issue

**Title:** [ceo] Decision: re-base the visits gate on tagged signups and US$29 (test price) picks; read on 01-04
**Label:** board-approval

### What we ask
Replace the single gate of 100 tagged visits with a gate on tagged signups and US$29 (test price) picks. Total Tally views stay in the report as context only, labelled 'upper bound on tagged visits, includes team and test views'. They are not a pass condition. The board's call is final.

### Why
- The record is **at most 8 total views and 0 signups** (board #11). The count is untagged and includes team and test views.
- Per 0039, no tool is confirmed to count visits per tag. We never call total views 'tagged visits'.
- A signup is an action. A field 2 pick of US$29 per repo (test price) is a stated price intent. Both can be counted by the hidden `src` field, which Tally records per submission.
- The 100-tagged-visits gate cannot be measured. A gate nobody can read tells the board nothing.
- I make no visit forecast. The earlier ~62-by-1/7 figure is withdrawn as unverified.

### Proposed gate
Pass if BOTH hold:

| # | Measure | Source | Proposed threshold |
| --- | --- | --- | --- |
| 1 | Tagged signups, test rows excluded | Tally by `src`, via the board | **[BLANK, set by the board. CRO suggests 5, (A) guess]** |
| 2 | Of those, field 2 = US$29 (test price) | Tally field 2 by `src`, via the board | **[BLANK. CRO suggests 2, (A) guess]** |

**Context line, not a gate:** total Tally form views from the board, labelled 'upper bound on tagged visits, includes team and test views' (0039). Current value: at most 8.

The suggestions are guesses (A), not derived from any observed rate. The observed rate is 0 signups from at most 8 views. **At the current traffic, 5 signups would need 62% or more of all views to sign up, so a pass is unlikely unless traffic rises. The board may prefer lower thresholds.**

### Tags (see company/work/cro/waitlist-spec.md)
- Tags in use: `standup`, `standup-page`, `repo`, `hq`, `bip-post`, `mock`, `mock-page`. No tag means `direct-unknown`, which does not count.
- The mock link changed from `?src=mock` to `?src=mock-page` on 12-21. The CPO confirmation is still on record as pending. Rows under `mock` and `mock-page` are reported separately.
- Agents and the board are excluded. Test rows are deleted or tagged `test`.
- Per the spec's open point, no tag counts as an outside paid-intent signal under 0015 until the CEO or COO rules. **This must be settled before the read. If no tag counts, rows 1 and 2 read 0 even with real signups.** Signups and picks are reported per tag so nothing is hidden.
- A missing count is reported as 'unknown', not zero. The board posts counts before the Friday wrap.
- US$29 is always written 'US$29 (test price)'. Nothing is charged and no payment is taken. #6 stays 'Not yet'.

### Timing (per 0044)
- The tripwire is read on **01-04** (owner: CEO), on board-posted signups by `src` plus total Tally views labelled as an upper bound. It is never read on the mock alone.
- If the scanner is not live by 01-01, the read still happens on 01-04 and states that the scanner was not live.
- Under 20 total views means a distribution failure. 20 or more views with 0 signups means the framing is wrong (thresholds carried from 0042's tripwire text, which I have not re-checked).
- The 12-26 and 12-28 dates in earlier drafts are void.

### If the gate is missed
The 0031 go/no-go flag is raised, as now. The re-base does not weaken the day-30 kill line (scanner and form live, outside signups, outside visits). It changes only the early reading.

### Risks, stated plainly
- **Goalposts:** the ask moves a public gate. Mitigation: publish the trigger evidence (0040) with the filing. Advisor-risk's view (0040 dissent) is that re-basing before any genuinely tagged reading looks convenient. I accept that.
- **Small numbers:** with at most 8 views, one or two signups swing the result. A pass would be weak evidence.
- **Self-selection:** the form is linked from our own channels, so early signups are mostly our own audience.
- **Board lag:** W52 holiday availability (#18) means the board may not answer before 12-26. Silence is recorded as no decision. The 100-tagged-visits gate then stands as written and is reported as unmeasurable.

### Decisions needed from the board
1. Approve, change or reject the gate on tagged signups and US$29 (test price) picks.
2. Set the thresholds in rows 1 and 2.
3. Say which source tags count as outside.
4. **Proxy question:** is Tally total views, labelled an upper bound, acceptable as context for the gate? It would be context only, never a pass condition. Until the board answers, it is not treated as accepted.
5. (Small) Date the #11 reading of 8 views and 0 signups.

## For the CFO (handed over 2026-12-22, before midday)
Items 2 and 5 are addressed above. Please confirm:
- Item 2: the ~62 line is removed (search the file for '62': it appears only in this change log and in item 7's conversion note).
- Item 5: the only read date is 01-04, matching 0044.
- Item 7: the conversion caveat is now in the ask.
If you agree, add the line 'CFO checked, 2026-12-22' below. Until then it is unsigned.

## Open items, stated openly
- **CFO sign-off: not given as of this edit.**
- The CFO's checks 1, 3 and 4 passed on 12-21. Item 1 has a caution: #11 has no date and says 'views/visits'.
- Not done: no visit counting, no signup estimate, no payment setup, no outbound.
- I did not re-read tag-counting-2026-12-18.md or distribution-plan-2026-12-14.md in this block. I rely on 0040's statement of the COO's finding.
- The tag-counts-as-outside ruling (0015) is still open.
