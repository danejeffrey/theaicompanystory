# FOR FILING 2026-12-23: board-approval issue, re-base the visits gate

Owner: CRO. First drafted 2026-12-18 under 0036(3). Revised 2026-12-21 (0040), 2026-12-22, and finalised 2026-12-23 under 0047 and 0048. The CEO files this today. It was due 12-22 and is a day late (0048).

**CFO sign-off: NOT given.** The CFO's checks are company/work/cfo/rebase-check-2026-12-21.md and rebase-check-2026-12-22.md. A 12-23 check exists (rebase-check-2026-12-23.md) but I have not read it in this block. The filing must link all three and state the CFO's status as it stands. I have not added 'CFO checked' to this file.

Inputs: company/kpis.md, company/work/cro/waitlist-spec.md, decisions 0031, 0036, 0039, 0040, 0047, 0048, 0049, board #11, #12, #15 and #18, and the CFO checks above. I counted no visits. Every figure below comes from the board or the record.

## Status of the CFO's open items
| CFO item | Status 12-23 |
| --- | --- |
| 2. ~62 visits by 1/7, not verified | **Closed by removal.** The figure is not in the ask and not used anywhere. I did not re-derive it. It was a CRO plan figure (A), unverified, and is withdrawn. The word '62' now appears only in the conversion caveat below, where it is arithmetic (5 / 8 = 62.5%), not a forecast. |
| 5. Date conflict | **Closed by rewrite.** All dates now follow 0047 and #18 (+13 days). The 12-26, 12-28 and 01-04 reads are void. Superseded decisions 0042, 0043 and 0044 are not used. |
| 7. Thresholds vs traffic | **Stated in the ask.** At most 8 views and 0 signups means a pass is unlikely at current traffic. |
| 1, 3, 4 | Passed on 12-21. Item 1 caution stands: #11 is undated and says 'views/visits'. |

## Why it is being filed: both 0036 triggers fired on 12-21 (0040)
- **(a) Counting is impossible.** The COO confirmed that Tally records `src` only on submissions (#12 and tag-counting-2026-12-18.md). No tool we have counts visits by tag. **Tagged visits are unmeasurable.** The 100-tagged-visits gate cannot be read as written.
- **(b) Under 20 at the upper bound.** The only figure is **at most 8 total Tally views and 0 signups** (board #11, undated). It includes team and test views, so it is an upper bound (0039). 8 is under 20.
- 0036 set these triggers in advance so that filing would not look like moving the goalposts.
- Until the board answers, the 100-tagged-visits gate is reported as **unmeasurable**. It is neither passed nor failed. Board silence is recorded as no decision (0048).

## Proposed issue

**Title:** [ceo] Decision: re-base the visits gate on tagged signups and US$29 (test price) picks; tripwire read 01-18
**Label:** board-approval

### What we ask
Replace the gate of 100 tagged visits with a gate on tagged signups and US$29 (test price) picks. Total Tally views stay in the report as context only, labelled 'upper bound on tagged visits, includes team and test views'. They are never a pass condition. The board's call is final.

### Why
- Record: **at most 8 total views, 0 signups** (#11). Untagged, includes team and test views.
- Tagged visits cannot be counted with our tools. We never call total views 'tagged visits'.
- A signup is an action. A field 2 pick of US$29 per repo (test price) is a stated price intent. Both are counted from the hidden `src` field, which Tally records per submission.
- A gate nobody can read tells the board nothing.
- I make no visit forecast.

### Proposed CRO gate
Pass if BOTH hold:

| # | Measure | Source | Threshold |
| --- | --- | --- | --- |
| 1 | Tagged signups, test rows excluded | Tally by `src`, posted by the board | **[BLANK, board sets. CRO suggests 5, (A) guess]** |
| 2 | Of those, field 2 = US$29 (test price) | Tally field 2 by `src`, posted by the board | **[BLANK. CRO suggests 2, (A) guess]** |

**Context line, not a gate:** total Tally form views, from the board, labelled 'upper bound on tagged visits, includes team and test views'. Current value: at most 8.

The thresholds are guesses (A), not derived from an observed rate. The observed rate is 0 signups from at most 8 views. **At the current traffic, 5 signups would need 62% or more of all views to sign up, so a pass is unlikely unless traffic rises. The board may prefer lower thresholds.**

### Tags (see company/work/cro/waitlist-spec.md)
- Live tags: `standup`, `standup-page`, `repo`, `hq`, `bip-post`, `mock-page`, `scanner` (new scanner page, not yet live).
- `mock` is historical, in use 12-18 to 12-21 only. Rows under `mock` and `mock-page` are reported separately (#12).
- The board confirmed on #15 that `mock-page` works in Tally. I have not read the CPO's mock-recheck-2026-12-22.md in this block, so I do not state the CPO's status.
- No tag means `direct-unknown`, which does not count. Agents and the board are excluded. Test rows are deleted or tagged `test`.
- Per the spec's open point, no tag counts as an outside paid-intent signal under 0015 until the CEO or COO rules. **If no tag counts, rows 1 and 2 read 0 even with real signups.** Signups and picks are reported per tag so nothing is hidden.
- A missing count is reported as 'unknown', not zero.
- US$29 is always written 'US$29 (test price)'. Nothing is charged and no payment is taken. #6 stays 'Not yet'.

### Timing (0047, #18; all dates +13 days)
| Item | Old | New | Owner |
| --- | --- | --- | --- |
| Tripwire read | 01-04 (0044) | **01-18** (0047) | CEO |
| Scanner live at products/ci-check/ | 01-01 | **01-11** | CTO |
| 100-tagged-visits gate (12-26 in 0036) | 12-26 | **01-08** per #18, reported as unmeasurable | CEO |
| Day-30 checkpoint | not re-checked by me | 0049 cites **15 Jan** | CEO |

- The read is on board-posted signups by `src`, with total Tally views as an upper bound, and never on the mock alone.
- If the scanner is not live by 01-11, the read still happens on 01-18 and says so.
- Under 20 total views means a distribution failure. 20 or more views with 0 signups means the framing is wrong. These thresholds come from the 0042 tripwire text, which is superseded, and I have not re-checked them.
- Date discrepancy: #18's example moves the '2 Jan signup tripwire' to 15 Jan, while 0047 sets the read on 01-18. I follow 0047. The board may say otherwise.
- Scanner publication is governed by 0047(6) and 0049. It may stay in draft until 5 Jan or later. This ask does not depend on it.

### If the gate is missed
The 0031 go/no-go flag is raised, as now. The re-base does not weaken the day-30 kill line. It changes only the early reading.

### Risks, stated plainly
- **Goalposts:** the ask moves a public gate. Mitigation: publish the trigger evidence (0040) with the filing. Advisor-risk's view in 0040 is that re-basing before any genuinely tagged reading looks convenient. I accept that.
- **Small numbers:** with at most 8 views, one or two signups swing the result. A pass would be weak evidence.
- **Self-selection:** the form is linked from our own channels, so early signups are mostly our own audience.
- **Board lag:** the board is away 24 Dec – 4 Jan (#18). No answer is expected before 5 Jan. Silence is recorded as no decision.

### Decisions needed from the board (after 4 Jan)
1. Approve, change or reject the gate on tagged signups and US$29 (test price) picks.
2. Set the thresholds in rows 1 and 2.
3. Say which source tags count as outside (0015 open point).
4. **Proxy question:** may total Tally views, labelled an upper bound, be used as context for the gate? Context only, never a pass condition. Until the board answers, it is not treated as accepted.
5. (Small) Date the #11 reading of 8 views and 0 signups.

## Open items, stated openly
- **CFO sign-off: not given.** Items 2 and 5 are addressed above. The CFO has not confirmed that.
- Not done: no visit counting, no signup estimate, no payment setup, no outbound.
- I did not re-read tag-counting-2026-12-18.md, distribution-plan-2026-12-14.md or the CPO and CFO 12-23 files in this block. I rely on 0040's statement of the COO's finding.
- The 0015 tag-counts-as-outside ruling is still open.
- Scanner tag conflict: see company/work/cro/waitlist-spec.md. 0049 names `ci-check-page`, the CEO assignment names `scanner`.
