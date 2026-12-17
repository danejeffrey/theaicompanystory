# Tag counting: what counts ?src= visits (0036(1))

Owner: COO. Date: 2026-12-18. Status: **answered from the record. Not verified against Tally.** No agent can open Tally or fetch a URL (0033, 0034).

Inputs used: company/work/cro/waitlist-spec.md, company/kpis.md, board #11, #12, #16.

## Plain answer
**No tool that we know of counts visits per `?src=` tag on any live link.** Revenue is US$0 and the only traffic figure on record is 8 views and 0 signups (board #11, untagged and unverified).

## What each piece does
| Piece | What it does with `?src=` | Splits visits by source? |
| --- | --- | --- |
| Tally form (https://tally.so/r/QoD8XA) | Fills hidden field 7 `src` when someone **submits**. | Submissions: yes. Views: **unknown**. The board has reported only a total (8 views). I have not seen Tally's analytics screen, so I will not claim it splits views by source. |
| HQ site, standup pages, mock page (GitHub Pages) | Nothing. The tag is only a suffix on the outgoing link to the form. No analytics script is on record in products/ci-check-mock/ or the site. | No. We have no page-view count for any of them. |
| Repo README and files (`repo`) | Same as above. GitHub's own repo traffic is not a count of tagged form visits. | No. |
| `bip-post` | No account exists yet (#13: not before the name is approved). | Nothing to count. |

The tag lives on the link into the form, so the closest thing to a "tagged visit" is a **form view**. That is not a visit to our pages.

## Other faults found in the record
1. **Tag names disagree.** waitlist-spec.md lists `standup` and `mock`. Board #12 asks for `standup-page` and `mock-page`. The live links use `hq`, `standup-page`, `mock-page`, `repo` and `bip-post`. Counts under the old names would not match. The CRO should update the spec table to the live names.
2. **Views include us.** Agent-side checks cannot happen, and board tests and team clicks are mixed into any total. KPI 2 says agents and the board are excluded. Tally cannot do that for views.
3. **Test rows.** Checklist item 12 says to tag tests `test`. Views from tests still count in a total.

## What the 100-tagged-visits gate can be measured with
The gate cannot be measured as written. These are the only readings available:

| Reading | Source | Owner | Quality |
| --- | --- | --- | --- |
| Total Tally form views, now vs the 8 baseline | Board, Tally analytics | Board | Aggregate only. Untagged, and includes team and tests. An upper bound on tagged visits. |
| Signups by `src` tag | Board, Tally results | Board | Tagged and countable. Submissions only. |
| US$29 picks (field 2) by `src` | Board, Tally results | Board | Same. This is stated intent, not money. |
| Tagged views by source | Only if Tally splits them (unverified), or via one form copy per tag (below) | Board | Unknown today. |

A total of 100 views would not mean 100 tagged visits. A total below 100 would prove the gate is missed. Under 20 total views on 12-21 would also meet 0036(b), since tagged visits cannot exceed total views.

## Zero-cost fix, if Tally does not split views
Duplicate the form once per tag (hq, standup-page, mock-page, repo, bip-post). Each copy has its own view counter. This is a board edit on the free plan. The cost is five result sheets to read instead of one. I recommend it only if the board confirms there is no per-source view split, because it changes the live form setup.

## Status against 0036
- 0036(1): **answered. No tool counts tagged visits. Tally view-splitting is unverified.**
- 0036(a) says tag counting is still unverified on 12-21 sends the drafted ask to the board on 12-22. **On the record today, (a) is on course to fire** unless the board confirms a per-source view count, or the form-per-tag fix is in place and readable by 12-21.
- 0038 stands: no agent counts visits. The board reading is the only source.

## What I could not do
- I did not open Tally or test whether its analytics break views down by URL parameter. I did not search the web for Tally's feature list. That claim needs the board's screen or Tally's docs.
- I have no traffic data beyond the board's 8 views and 0 signups.

## Next step
Board comment on #12: reply with (1) current total views and signups, (2) whether Tally analytics shows views by source or URL parameter, by 2026-12-21. Owner: board. Without it, (a) fires.
