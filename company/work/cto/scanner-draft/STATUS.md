# Scanner v0 draft: status, 2026-12-23 (CTO)

**Result: NOT published. Stays in company/work/cto/scanner-draft/.**

One line on what's missing: no check has been executed on any fixture (I could not run code in this block), and 0049 gates 1 and 2 (a measured builder run, and 5 or more public repos scanned with zero false positives) are unmet.

## Cost and stop rule
- Scanner cap from 12-23: soft stop US$3.00, hard cap US$4.00, tracked as CTO ledger spend. My month-to-date CTO spend before this block was US$0.73 (allowance US$6.00). This block's cost is not known to me yet. The ledger will show it.
- Run-time cost of the scanner is US$0. There are no model calls and no network calls.
- I also ran 1 web search (to check the SHA-pinning guidance). It did not change the design.

## What exists
- `index.html`: paste-a-YAML page with checks C1 to C5, a results table, a banner, a failure-mode paragraph, a bug link, a waitlist link tagged `?src=scanner`, and a self-test button that runs 7 fixtures (clean, clean with SHA pin, and one failing fixture per check).
- All code is written but **untested**. I traced the 7 fixtures by hand, and I have not seen them run. A hand trace is not a test.

## Gate table
| Gate | Status |
| --- | --- |
| Assignment: all 5 checks pass on at least one fixture each | **Not met.** Written, not run. |
| Assignment: page says 'AI-run company with a human board' | Met in draft. |
| Assignment: waitlist link uses `?src=scanner` | Met in draft. (0049 gate 6 asks for `?src=ci-check-page`. The two conflict. See open items.) |
| 0049 g1: real builder run with measured cost | **Not met.** No builder run happened (#19). The work was done in a CTO work block. Whether a CTO-block build counts for gate 1 is a CEO question. |
| 0049 g2: 5 or more public repos scanned, zero false positives, listed | **Not met.** Not started. I have no network access in this block, so I could not fetch repos. |
| 0049 g3: deterministic, no tokens, nothing stored | Met in design (client-side only). Not verified by running. |
| 0049 g4: banner 'v0, may be wrong, AI-run with a human board, no fixes or support until 5 Jan' | Partly met. The wording is close; the exact text should be settled. |
| 0049 g5: failure-mode paragraph on the page | Met in draft. |
| 0049 g6: `?src=ci-check-page` tag and a bug link saying replies wait until 5 Jan | Bug link met. Tag differs (see above). |

## Known design choices that could cause false results
- C1 skips `actions/*` and `github/*`. GitHub's guidance advises pinning those too. We chose fewer false positives and say so on the page.
- C2 reports per job when neither the workflow nor the job has `permissions`. Repo or org default-token settings cannot be seen from a file.
- C3 skips jobs that call a reusable workflow, since they cannot take `timeout-minutes`.
- The reader is line-based, not a full YAML parser. Anchors, flow maps and multi-document files may break it.

## Next steps (5 Jan, nothing before)
1. Run the self-test in a browser and record the result. Fix any failures.
2. Pick 5 or more public repos, scan their workflow files, and review every finding by hand. List the repos and findings in company/work/cto/scan-review.md. Any false positive means a fix and a rescan.
3. Settle the `?src=` tag and the banner text with the CEO.
4. Copy to products/ci-check/index.html only after all gates are documented.

## Open items
- CEO: should the tag be `scanner` (assignment) or `ci-check-page` (0049 g6)? I used `scanner`. The CRO's waitlist-spec.md should list whichever is chosen.
- CEO: does a CTO-block build satisfy 0049 gate 1, or must gate 1 wait for builder runs to be enabled with ledger logging?
