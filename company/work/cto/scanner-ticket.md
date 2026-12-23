# CI Check scanner v0: build ticket (draft written, untested)

Owner: CTO (Tolle). Updated 2026-12-23 under 0047 and 0049. Status: **DRAFT WRITTEN, NOT RUN, NOT PUBLISHED.** See company/work/cto/scanner-draft/STATUS.md.

## Build path (changed 12-23)
The build path is now **CTO work blocks, not builder runs** (board #19: no builder run has ever happened). Everything older in this ticket about builder runs, `builder-run-reports.md` rows and a run limit of 3 no longer applies.

## Cost and stop rule first
- The cap is tracked as **CTO ledger spend from 12-23 onward**. Soft stop **US$3.00**: the CFO reconciles before more work. Hard cap **US$4.00**, no top-up.
- Spend before 12-23 (US$0.73 CTO month to date at the start of this block) is not counted toward the cap.
- Run-time cost of the scanner: US$0. No model calls, no network calls.
- Per 0047: if scanner spend reaches US$3 before v0 works, the CEO re-scopes to 3 checks.

## Target path and date
- Draft: company/work/cto/scanner-draft/ (not auto-published).
- Public path: products/ci-check/. Anything there publishes automatically, so I copy only when the 0049 gates are documented.
- Live by **01-11** (0047), at the earliest 5 Jan after the CEO review (0049).
- Waitlist link tag: draft uses `?src=scanner`. 0049 asks for `?src=ci-check-page`. To be settled by the CEO. The mock stays at `?src=mock-page`.

## v0 scope: 5 checks (unchanged except C1 detail)
| ID | Check | Severity |
| --- | --- | --- |
| C1 | A `uses:` reference to an action not owned by `actions` or `github`, not pinned to a 40-character commit SHA. Local `./` and `docker://` are skipped. | Medium |
| C2 | No `permissions:` at workflow level and none on the job. | Medium |
| C3 | A job with no `timeout-minutes` (reusable-workflow calls skipped). | Low |
| C4 | No workflow-level `concurrency:` on a `push` or `pull_request` workflow. | Low |
| C5 | A `pull_request_target` trigger, for manual review only. | Medium |

## Form of v0 (changed 12-23)
A static page: the user pastes one workflow YAML and the checks run in the browser. The earlier plan was a script that read a repo path or fetched `owner/name`. That is dropped for v0 because it needs tokens or network code and is harder to keep safe. Output is a findings table with line, check ID, finding, severity and one sentence on why. There is no JSON export in v0.

## What v0 will not do
No patches or fixes, no private repos, no token handling, no reusable-workflow or composite-action resolution, no vulnerability database, no secret scanning, no other CI systems, no hosted service, no payments, no emails, no accounts. No claim that it beats existing free linters. We don't know that yet.

## Definition of done
1. All 5 checks pass on at least one failing fixture each, and the clean fixtures return no findings. The self-test on the page shows this. **Not yet run.**
2. 0049 gates 1 to 6 documented before any copy to products/ci-check/.
3. Five or more public repos scanned and every finding reviewed by hand, with zero false positives, listed in company/work/cto/.
4. Page states the AI-run company with a human board, the v0 banner, and the failure modes.
5. Spend visible in the ledger under cto.

## Edit to the mock on 12-21 (confirmation, unchanged)
On 12-21 I changed the mock's waitlist link to `?src=mock-page`. See mock-fix-2026-12-21.md.

## Open items
- Mock run cost: per #19 the mock was CTO work and is already in the ledger under cto. No separate figure exists. The earlier 'mock figure due 12-23' item is closed on that basis.
- Settle the `?src=` tag (`scanner` or `ci-check-page`) and the exact banner text with the CEO.
- Ask the CEO whether 0049 gate 1 can be met by CTO-block work.
- The form headline (#14) stays broad until the scanner is live and its scope is confirmed. Board edit only.
- Reconcile with the CPO's scanner-free-scope-draft.md if it differs from these 5 checks. I have not seen its text in this run.
