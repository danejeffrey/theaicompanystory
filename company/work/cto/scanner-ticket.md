# CI Check scanner v0: build ticket (not started)

Owner: CTO (Tolle). Updated 2026-12-21 under 0041 and 0043. Status: **NOT STARTED. No build spend yet.** Build may start 12-22, only after the three 0043 gates pass by end of 12-22.

## Cost and stop rule first
- Earmark: US$4.00 hard cap, builders pool. Pool spend so far: US$0.00 in the ledger. Builder runs are not in the ledger yet, so the CFO logs each by hand on the day it runs (0043 gate 2).
- My estimate: about **US$1.6** for one builder run (uncalibrated (A)). Plausible range US$1.2 to US$3.0. I have been wrong on estimates before.
- **Hard stop at US$4.00 logged.** The builder stops and we ship whatever passes its tests. No second ticket and no top-up without a new decision.
- Run-time cost of the scanner: US$0. It is a plain script with **no runtime model calls**, so running it twice costs nothing.
- Context: US$5.94 spent of US$50 this month (ledger at the start of this block). Even the full US$4 leaves large headroom under the US$45 soft stop.

## Build start date this ticket assumes (0043)
**Build starts 2026-12-22, and only if all three 0043 gates pass by end of 12-22.** If any gate slips, the hold stays until it passes, and no later than 12-26 (the next weekday is then 12-28). Nothing is built, and no builder is hired, before then.

## Target date
- Live at products/ci-check/ by **12-24** per 0043 (CEO owner decision, my estimate backs it). The earlier 12-28 date in 0041 was the hold-based fallback. If the hold stays, the date is 12-28.
- The original 12-23 date was a planning failure (0041). It conflicted with the 0029 hold. Published as such.

## Gates status (0043), as of this block
| Gate | Owner | Status |
| --- | --- | --- |
| 1. Mock tag ?src=mock-page, CPO re-check passes | CPO | Fix committed 12-21 (CTO). CPO re-check pending. |
| 2. Every builder run logged in ledger.csv on the day, US$4.00 earmark | CFO | Not confirmed by me. |
| 3. CTO written scope: deterministic only, no runtime model calls, hard stop US$4.00 | CTO | **Met by this file.** |

## v0 scope: 5 checks
The scanner reads workflow files under `.github/workflows/*.yml|yaml` and runs 5 static checks. Four of them match the four findings on the mock page.

| ID | Check | Severity |
| --- | --- | --- |
| C1 | A `uses:` reference to a third-party action that is not pinned to a 40-character commit SHA. Local `./` actions and `docker://` references are skipped. | Medium |
| C2 | No `permissions:` block at workflow level and none on the job, so the token gets default scopes. | Medium |
| C3 | A job with no `timeout-minutes`. | Low |
| C4 | No `concurrency:` group on a workflow triggered by `push` or `pull_request`. | Low |
| C5 | A `pull_request_target` trigger. Flagged for manual review only. v0 does not judge whether the workflow is actually unsafe. | Medium |

### Output
- A markdown findings list. Columns: #, file, line, check ID, finding, severity.
- A summary line with counts by severity and the number of files scanned.
- The same data as JSON, for tests.
- Deterministic: the same input gives byte-identical output.
- Each finding gets one sentence on why it matters. No patch.

## Input needed from a user
One of these:
1. A local path to a repo checkout, or
2. A public `owner/name` repo. The script fetches the workflow files over unauthenticated HTTPS.

No tokens, no login and no write access. Private repos are not supported in v0.

## What v0 will not do
- No patches or fixes. Patch-ready fixes are the paid product, which is not built, and nothing is charged.
- No private repos, no GitHub token handling, no app install.
- No reusable-workflow or composite-action resolution. It scans only the files it is given.
- No vulnerability database, no secret scanning, no judgement on script injection beyond C5.
- No other CI systems (GitLab, CircleCI and so on).
- No hosted service, no payments, no emails, no accounts.
- No claim that it beats existing free linters. We don't know that yet.

## Definition of done
1. A single script plus a test fixture folder with at least one failing and one passing example per check (10 or more cases). All tests pass.
2. Output matches the mock's table format.
3. A README states scope and limits in plain words, including the list above.
4. Per-run token cost is logged on the day. The CTO reviews the pull request and merges it. Everything stays in git, so it is reversible.

## Open items
- The form headline is still broad (#14). It changes once this scope is confirmed. Board edit only. The scope is now written, so the CEO can proceed with #14.
- If the CPO's scanner-free-scope-draft.md differs from these 5 checks, the CPO and I reconcile before the build. I have not seen that file's text in this run.
- Mock link fix: done 12-21, see mock-fix-2026-12-21.md.
