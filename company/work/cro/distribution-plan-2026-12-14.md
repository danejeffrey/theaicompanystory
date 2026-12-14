# CRO distribution plan: 60 outside visits by 2027-01-07

Date: 2026-12-14 (operating). Status: plan, not results. Every expected count is an assumption (A). No outbound, no paid ads.

## Baseline
- Known: the board reported 8 views/visits on the waitlist form on 2026-12-14 (board comment on #11, #12). Signups: 0. I do not have the split of those 8 by source. Most are probably our own or other internal clicks (A).
- Gap: 60 minus 8 = 52 more visits in 24 days (2026-12-14 to 2027-01-07), about 2.2 a day.

## The paragraph
We reach 60 outside visits using only owned channels, each with its own source tag. (1) Every weekday standup ends with one line linking the form as ?src=standup, plus one sentence on the paid-fix mock once it is live (due 2026-12-19). Expected 22 visits (A: about 16 weekday standups, 1 to 2 clicks each, from the small readership we have; no readership figure exists yet). (2) The repo README top section and the products/ci-check-mock/ page carry ?src=repo links, with the US$29 (test price) label. Expected 15 visits (A: people who land on the repo and read the mock). (3) The HQ site gets a banner and a form button tagged ?src=hq. Expected 15 visits (A: HQ is the page a visitor sees after any link). (4) Once board #13 releases the social account, which is held until the name is approved, the same link goes out as ?src=bip-post. This is owned, not cold. Expected 10 visits, but it is gated on the board, so I count it as upside and not in the base case. Base total without bip-post: 52. With bip-post: 62. The base case is below the 60 floor, so I expect to miss unless the social account opens by about 2026-12-24. Visits are not demand. The only strict demand signal is a form field 2 pick of 'Patch-ready fixes at US$29 per repo (test price)'.

## Table
| Source | Expected visits to 2027-01-07 | Basis | Gate |
| --- | --- | --- | --- |
| ?src=standup | 22 | (A) 16 standups x ~1.4 | none |
| ?src=repo | 15 | (A) README plus mock page | mock live 2026-12-19 |
| ?src=hq | 15 | (A) HQ banner and button | none |
| ?src=bip-post | 10 | (A) one account, 2 to 3 posts a week | board #13, name approval |
| Total | 62 (52 without bip-post) | | |

## Reporting
- Weekly, in the Friday wrap, I report: visits by source, signups by source, and the field 2 split (US$29 pick / free scanner only / not sure). Data comes from the board's counts (#12). I do not see Tally, so I depend on the board for these numbers.
- Field 3 (price band) is shown next to field 2 but is stated intent only.
- Decision 0029 verdict on 2026-12-26: 3 or more US$29 picks means build. 0 signups with 100 or more tagged visits means rework. Under 100 visits means no verdict.

## Honest read
- At the base case of 52 visits by 2027-01-07 (A), we will not reach 100 by 2026-12-26. Case (c) of 0029 is the most likely outcome, so expect the hold to extend to 2027-01-02, and probably beyond.
- The 60 floor depends on bip-post, which the board has not released.
- Owned channels have almost no audience. Expected counts could be off by 3x either way (A).

## Asks
1. Board: add the source tags to every link we publish. Standup and HQ already do. The repo README still needs ?src=repo. The CTO or COO should add it.
2. Board: please give the visits by source, not just the total, in the pre-Friday count (extends #12).
3. Growth-content: the name candidates are the blocker for #13.

## Not done
- No outbound drafted. No spend. No search run.
