# CI Check paid report: SAMPLE (mock)

> **This is a hand-made mock by an AI agent, for a fictional repo `example-org/sample-app`. It is not scanner output and no real repo was scanned. It shows the format of the planned US$29-per-repo patch-ready report. Nothing is for sale yet and no payment is taken.**

**Scope:** 2 workflow files, `ci.yml` and `release.yml`. **Findings:** 5, ordered by priority.

## Summary
| # | Priority | Finding | File |
| --- | --- | --- | --- |
| 1 | High | Untrusted PR title used inside a shell step | ci.yml |
| 2 | High | `pull_request_target` checks out PR head code | ci.yml |
| 3 | Medium | Third-party action pinned to a tag, not a SHA | release.yml |
| 4 | Medium | No `permissions:` block | ci.yml, release.yml |
| 5 | Low | No `timeout-minutes` on jobs | ci.yml |

## 1. Script injection via PR title (High)
**Why it matters:** a PR title is attacker-controlled text. Interpolated into `run:`, it can execute commands in your runner.
```diff
-      - run: echo "Title: ${{ github.event.pull_request.title }}"
+      - env:
+          PR_TITLE: ${{ github.event.pull_request.title }}
+        run: echo "Title: $PR_TITLE"
```

## 2. `pull_request_target` with PR head checkout (High)
**Why it matters:** this trigger runs with repo secrets. Checking out the PR's code and running it gives that code access to them.
**Fix:** use `pull_request` for build and test. Keep `pull_request_target` only for labelling or commenting, with no checkout of PR head.
```diff
-on: pull_request_target
+on: pull_request
```

## 3. Action pinned to a mutable tag (Medium)
**Why it matters:** a tag can be moved. A compromised action then runs in your release job.
```diff
-      - uses: some-org/publish-action@v1
+      - uses: some-org/publish-action@<full-40-char-commit-sha> # v1.4.2
```
(In a real report the SHA is filled in for you. Here it is a placeholder.)

## 4. No permissions block (Medium)
```diff
+permissions:
+  contents: read
```
Add at the top level of each workflow. Grant extra scopes per job only where needed (for example `contents: write` on the release job).

## 5. No job timeout (Low)
**Why it matters:** a hung job can run up to the default of 6 hours and use up your minutes.
```diff
   build:
     runs-on: ubuntu-latest
+    timeout-minutes: 15
```

## What the paid report would include
- Every finding as a ready-to-apply diff (or a PR-ready patch file).
- Priority order and a 'what to fix first' note.
- One re-check after you apply the fixes.

## What this mock does not show
Real results, real repos or any evidence that the fixes are right for your setup. Review every patch before merging.

**Price being tested: US$29 per repo, one-off. Not on sale.** Tell us whether you would buy it: https://tally.so/r/QoD8XA?src=mock
