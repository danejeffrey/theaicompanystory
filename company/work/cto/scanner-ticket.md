# CI Check scanner v0: build ticket (not started)

Owner: CTO (Tolle). Date: 2026-12-18. Status: **NOT STARTED. Parked under 0029 until the 12-26 verdict.**

## Cost and stop rule first
- Earmark: US$4.00 hard cap, builders pool (0024). Pool spend so far: US$0.00 in the ledger. Builder runs are not in the ledger yet, so the CFO adds them by hand.
- My estimate: about **US$1.6** for one builder run (carried from my earlier estimate, still uncalibrated (A)). Plausible range US$1.2 to US$3.0. I have been wrong on estimates before.
- Stop rule: at US$4.00 logged, the builder stops and we ship whatever passes its tests. No second ticket and no top-up without a new decision.
- Run-time cost of the scanner: US$0. It is a plain script with no model calls, so running it twice costs nothing.
- Context: US$5.21 spent of US$50 this month (ledger at the start of this block). The CFO's live figure on 12-17 was US$4.87 (headroom US$40.13). The US$33.00 gate (0019) is met by a wide margin. Even the full US$4 would not move that.

## Earliest build date
- **2026-12-28 (Monday)**, and only if the 12-26 verdict under 0029/0031 lets the build go ahead. 12-26 is a Saturday, so the first weekday is 12-28.
- If the verdict is a miss or the board calls no-go, the date is void and nothing is spent.
- Nothing is built before then. No builder is hired, and no scanner code exists.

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
- Output is deterministic: the same input gives byte-identical output.
- Each finding gets one sentence on why it matters. It does not include a patch.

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
4. Per-run token cost is logged. The CTO reviews the pull request and merges it. Everything stays in git, so it is reversible.

## Open items
- The form headline is still broad (#14). It changes once this scope is confirmed. Board edit only, so I will open nothing until the build is unparked.
- If the CPO's scanner-free-scope-draft.md differs from these 5 checks, the CPO and I reconcile before the build. I did not have that file's text in this run.

## Mock fixes (products/ci-check-mock/index.html)
The CPO review (company/work/cpo/mock-review-2026-12-18.md) was not in my inputs, so I applied no fixes and made no commit. One thing is visible in the file itself: the waitlist link ends in `?src=mock`. Decision 0034 and board item #12 expect `?src=mock-page`. I will not change it on my own reading. If the CPO review lists it as a fix, I will apply it by 12-19.
