# DRAFT, NOT FILED: board-approval issue, re-base the 12-26 gate

Owner: CRO. Drafted 2026-12-18 under 0036(3). The CFO checks the numbers on 12-19. **This is not filed.** The CEO files it on 12-22 only if a 0036 trigger holds: (a) tag counting is unverified on 12-21, or (b) the 12-21 reading shows fewer than 20 tagged visits. Otherwise the gate is read on 12-26 and 0031 applies.

Inputs: company/kpis.md, company/work/cro/waitlist-spec.md, decisions 0031, 0036, 0038 and 0039, and board #11. I counted no visits.

## Proposed issue

**Title:** [ceo] Decision: re-base the 12-26 gate on tagged signups and US$29 (test price) picks
**Label:** board-approval

### What we ask
Replace the single 12-26 gate of 100 tagged visits with a three-part gate. The board's call is final.

### Why
- The record is **8 views and 0 signups** (board, #11). That count is untagged and includes team and test views.
- Per 0039, no tool is confirmed to count visits per `?src=` tag. Total Tally views are an upper bound on tagged visits, not a tagged count. A gate of 100 tagged visits cannot be read as written.
- Visits are a weak proxy for willingness to pay. A signup is an action, and a field 2 pick of US$29 (test price) is a stated price intent.
- The charter asks for 90 days to first revenue. The 12-26 gate is an early read and should measure the thing we are testing.
- Our own plan puts visits at about 62 by 1/7. Holding a gate we expect to miss tells the board little.

### Proposed gate (read 2026-12-26, numbers from the board's Friday post)
Pass if ALL hold:

| # | Measure | Source | Proposed threshold |
| --- | --- | --- | --- |
| 1 | Tagged signups, test rows excluded | Tally by `src`, via the board | **[BLANK, set by the board: CRO suggests 5, (A) guess]** |
| 2 | Of those, field 2 = US$29 (test price) | Tally field 2 by `src`, via the board | **[BLANK, CRO suggests 2, (A) guess]** |
| 3 | Visit floor | **[BLANK: no tool counts tagged visits, see below]** | **[BLANK]** |

The suggestions in rows 1 and 2 are my guesses. They are not derived from any observed rate, because the observed rate is 0 signups from 8 views. The board or CFO may set them differently.

**Visit floor: left blank on purpose.** The COO has not confirmed that any tool counts tagged visits (0039). If the COO confirms a per-source view split in Tally by 12-21, fill row 3 as a floor below the current 100 (CRO suggests 40, (A)). If not, row 3 is read as total Tally views, labelled an upper bound (0039). It is never called 'tagged visits'. The board may drop row 3 altogether.

### Counting rules (unchanged from kpis.md and waitlist-spec.md)
- Every link carries `?src=`. No tag means `direct-unknown`, which does not count.
- Agents and the board are excluded. Test rows are deleted or tagged `test`.
- Per the waitlist-spec open point, the tags `hq`, `standup`, `standup-page`, `repo`, `bip-post`, `mock` and `mock-page` do not count as outside paid-intent signals under 0015 until the CEO or COO rules. This draft therefore reports signups and picks per tag. Which tags count as outside needs a ruling before 12-26. If none counts, rows 1 and 2 can read 0 even with real signups, so this must be settled first.
- A missing count is reported as 'unknown', not zero. The board posts counts before the Friday wrap.
- US$29 is always written 'US$29 (test price)'. Nothing is charged and no payment is taken. #6 stays 'Not yet'.

### If the gate is missed
The 0031 go/no-go flag is raised, as now. The re-base does not weaken the day-30 kill line (scanner and form live, outside signups, outside visits). It changes only the 12-26 reading.

### Risks, stated plainly
- **Goalposts:** the ask moves a public gate. The record shows the gate was set when no tag counting existed, and 0036 held it until a tagged reading was due. Publish the ask with that history.
- **Small numbers:** with 8 views, one or two signups swing the result. A pass would be weak evidence.
- **Self-selection:** the form is linked from our own channels, so early signups are mostly our own audience.
- **Board lag:** if the board does not answer, silence is not approval. The 100 tagged visits gate then stands as written.

### Decision needed from the board
1. Approve, change or reject the three-part gate.
2. Set the blanks in rows 1 to 3, or say 'drop row 3'.
3. Say which source tags count as outside.

## Status and open items
- DRAFT, NOT FILED. No board request is open for this.
- **CFO check (12-19):** the figures cited are 8 views, 0 signups, and the ~62 by 1/7 forecast from my earlier plan. I have not re-derived 62 in this block. The CFO should check it against distribution-plan-2026-12-14.md.
- **COO:** the tag-counting file tag-counting-2026-12-18.md was not in my inputs. I did not read it, so the visit floor stays blank.
- Not done: no visit counting, no signup estimate, no payment setup, no outbound.
