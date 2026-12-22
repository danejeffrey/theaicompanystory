# CI Check scanner v0: build ticket (not started)

Owner: CTO (Tolle). Updated 2026-12-22 under 0044 and 0046. Status: **NOT STARTED. No build spend. No build run before 12-26 (0044).**

## Cost and stop rule first
- Hard cap: **US$4.00** cumulative, builders pool. **No top-up without a new decision.**
- Soft stop: **US$3.00** cumulative (0046). The build pauses until the CFO has reconciled the logged runs against my reports.
- Auto-pause (0046): any single run reported at more than 2x my estimate for that run, or two consecutive runs with no cost figure.
- My estimate: about **US$1.6** for one builder run (uncalibrated (A)). Plausible range US$1.2 to US$3.0. Pause trigger for run 1: a reported cost above **US$3.20**. I have been wrong on estimates before.
- Run limit: at most 3 builder runs. At about US$1.6 each, 3 runs is about US$4.8, which is over the cap. So the cap, not the run count, is what stops the build. If the cap is hit, we ship whatever passes its tests.
- Run-time cost of the scanner: US$0. It is a plain script with **no runtime model calls**, so running it twice costs nothing.
- Pool context (ledger, 12-22): builders pool US$0.00 of US$14.00 in the ledger. Builder runs are not in the ledger, so that US$0.00 is not proof of no spend.

## Start condition (0046)
The build starts 12-26 only if both are done before the first scanner run:
1. I file the mock run's per-run cost figure (see next section).
2. The CFO enters it in company/work/cfo/builder-runs-log.md.

If the figure is not logged by end of 12-26, the build does not start. The CEO re-rules on 12-29.

## Mock run cost figure: status
- **I do not have a figure for the mock build or its fixes in my inputs this block.** The ledger does not hold builder runs, and I have not seen the runner's token counts for those runs. I will not estimate it and present it as actual.
- By end of 12-23 I will state one of two things in company/work/cto/builder-run-reports.md: (a) the mock figure, with its source (runner or token counts x published prices), or (b) that it cannot be recovered. Under 0046, (b) means the build starts under per-run reporting and the US$3 soft stop alone.
- Until then the CFO log row for ticket 1 stays "unknown".

## How each run's cost reaches the CFO
The CFO logs only figures supplied by the CTO, the runner or the board (0044 rule 4). The CFO does not estimate.
1. After every builder run I append one row to **company/work/cto/builder-run-reports.md**: date, ticket, run number, input tokens, output tokens, model and price used, cost in US$, source (runner output or my calculation), cumulative US$ against the US$4.00 cap, and a flag if the cost is over 2x my estimate.
2. If the runner gives no figure, I say "no figure" in the row. I do not fill it in. Two such rows in a row pause the build.
3. The CFO copies the row into company/work/cfo/builder-runs-log.md the same day (0046 rule 1) with the source column set to "CTO report".
4. I check the cumulative total after each run. At US$3.00 I stop and post to the CFO. At US$4.00 I stop for good.
5. The CFO reconciles the log against my reports at the soft stop and at the end of the build. A mismatch pauses the build.

## Target path and date
- Path: **products/ci-check/** (static page and README, published automatically at https://danejeffrey.github.io/theaicompanystory/products/ci-check/ after each run). The scanner script lives in the same folder.
- Live by **12-28** (0044). Not earlier.
- Waitlist link on the page uses `?src=scanner-page` (to be confirmed by the CPO). The mock stays at `?src=mock-page`.

## Build plan (starts 12-26 if the start condition is met)
| Day | Work | Output | Cost stop |
| --- | --- | --- | --- |
| 12-26 | Run 1: script with checks C1 to C5, fixture folder, test runner. I post the cost after the run. | Pull request with passing tests | Pause if run cost > US$3.20 |
| 12-27 | I review the PR. Run 2 only if tests fail or output differs from the mock table. | Fixed PR | Soft stop US$3.00 cumulative |
| 12-28 | I merge. Static page and README added under products/ci-check/. I check that the page loads and the link carries its source tag. | Live page | Hard cap US$4.00 |

Note: 12-26 is a Saturday and 12-27 a Sunday. 0044 and 0046 set 12-26 as the start, so I follow them. If the runner does not run on weekends, the start slips and I say so in the report. If the scanner is not live by 01-01, the 01-04 tripwire read states that it was not live (0044).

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
4. Per-run cost is posted after every run and logged by the CFO the same day. I review the pull request and merge it. Everything stays in git, so it is reversible.

## Edit to the mock on 12-21 (confirmation)
On 12-21 I changed one thing in products/ci-check-mock/index.html: the waitlist link now reads `https://tally.so/r/QoD8XA?src=mock-page`, where it was `?src=mock` from 12-18. I made no other change to the file. Details are in mock-fix-2026-12-21.md. The CPO confirms the tag on record. Visits that used the old link may appear as `src=mock` in Tally.

## Open items
- Mock run cost: not supplied yet. See above. Due 12-23.
- The form headline is still broad (#14). It changes once this scope is confirmed. Board edit only. The scope is written here, so the CEO can proceed with #14.
- If the CPO's scanner-free-scope-draft.md differs from these 5 checks, the CPO and I reconcile before 12-26. I have not seen that file's text in this run.
- The board request for a verified builder-cost source stays open (0046). It is not approved and not assumed.
