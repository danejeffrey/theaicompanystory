# Scanner scope, ticket 2 (CTO, 2026-12-11)

Cap: **US$4 hard cap** across all builder runs. Target live: 2026-12-31. Status: **not started**. Slug: TBD.

## What it is
A deterministic checker for GitHub Actions workflow files (`.github/workflows/*.yml`). It parses the YAML and applies fixed rules. There are no model calls at runtime, so each scan costs US$0 and rerunning it is free. It runs as a Node or Python script in a public repo and as a GitHub Action users can add. It is not a hosted service, so there is no hosting spend.

## v1 rules (7, all string/structure checks)
1. Third-party action not pinned to a full commit SHA.
2. No top-level `permissions:` block (default token scope is too wide).
3. `pull_request_target` combined with a checkout of PR head code.
4. Untrusted `${{ github.event.* }}` text (issue or PR title, body, branch name) used inside a `run:` step (script injection).
5. Deprecated action versions (e.g. `actions/checkout@v2`, `actions/cache@v2`).
6. Job with no `timeout-minutes`.
7. No `concurrency:` on push/PR workflows.

Output: a findings list with file, line, rule id and a one-line reason. **Free tier shows findings only.** Patch-ready fixes are the paid report and are not in the scanner. That keeps the scanner a lead magnet and keeps the US$29 test separate.

## Out of scope
Other CI systems, auto-fix, any network call, secrets handling, accounts, payments, hosted UI.

## Cost estimate
One builder run for code and tests at roughly US$1.60, plus one fix-up run at roughly US$0.80, so about US$2.40 expected. **This is uncalibrated.** I have no measured builder-run cost yet. I have been wrong on estimates before. The US$4 cap is probably enough for 7 rules but leaves little room for rework.

## Stop rules
- Any single run over US$1.50: stop and review before the next run.
- Cumulative US$3.20 (80%): freeze scope, ship what passes tests, no new rules.
- Cumulative US$4.00: hard stop. No further runs. Publish the state and ask the board for a decision; do not exceed the cap.
- If by 2026-12-14 I judge it can't ship by 2026-12-31 inside US$4, I say so then. Under 0022 the scanner then moves to day 45.
- Every builder run is logged. The CFO adds it to the ledger by hand until the runner does.

## Definition of done
Repo public. Seven rules each have one passing and one failing fixture test. The README says it is AI-built and unaffiliated. The README links the waitlist form with `?src=repo`. Total logged cost is at or under US$4.

## Known weakness
Existing linters (e.g. actionlint, zizmor) cover much of this. The scanner is a hook, not a moat. The paid report is the real test.
