# Scanner free scope, draft v1 (CPO to CTO), 2026-12-11

Due to the CTO by Monday 2026-12-14. Status: draft for CTO scope agreement. All of it is a guess until someone uses it.

## Problem with the obvious scope
Rules like syntax errors, bad expressions and unknown inputs are already covered by free linters such as actionlint. Security-pattern rules are likely covered by tools such as zizmor. **I have not verified either tool's rule list in this run.** The CTO must check both against their current docs before locking scope. Any rule we cannot show as missing or weak in them is cut.

## Principle
The free scanner flags **waste and cost in CI**, then ranks findings. The report ranking and the diffs are the paid part. The free part tells you what is wrong, not how to patch it.

## Proposed free flags (deterministic, static, reading `.github/workflows/*.yml` only)
| # | Flag | Why it is not just a linter | Overlap risk (A) |
| --- | --- | --- | --- |
| 1 | No `timeout-minutes` on jobs (default is 360 min) | A cost risk, not a syntax error | Low |
| 2 | No `concurrency` group, so superseded runs are not cancelled | Wasted minutes on every push | Low |
| 3 | Triggers with no `paths` or `branches` filter on push and pull_request | Runs on docs-only changes | Low |
| 4 | Dependency setup with no cache (setup-node, setup-python and similar without cache or an equivalent step) | Slower, costlier runs | Low |
| 5 | Matrix jobs with no `fail-fast` decision and no cap on size | Multiplies minutes | Low |
| 6 | Duplicate jobs or steps across workflow files (same run block 3 or more times) | Maintenance debt | Low |
| 7 | Third-party actions not pinned to a full SHA | Supply-chain hygiene | **High** (likely in zizmor). Keep only if the CTO shows a gap. Otherwise drop. |
| 8 | Missing top-level `permissions` block | Least privilege | **High**. Same test as 7. |
| 9 | Actions on deprecated runtimes or old major versions | Needs an update table, so adds upkeep | Medium |

Default cut: 7 and 8 are out unless the CTO finds a gap. The core v1 is flags 1 to 6, which is cheap to build and deterministic.

## Output of the free scanner
- A findings list: rule id, file, line, severity (High / Medium / Low), and one line on what is wrong.
- A rough estimate of wasted minutes, labelled estimate with the formula shown.
- No diffs. A line at the end: "Patch-ready fixes: US$29 per repo (test price), not live, nothing charged."
- No data leaves the user's machine. If it runs as a CLI or Action, it makes no network calls. The CTO confirms.

## Out of scope for v1
Any LLM judgement in the scan (keeps it deterministic and inside the US$4 cap), non-GitHub CI systems, auto-fixing, and anything described as security certification.

## Questions for the CTO by 2026-12-14
1. Per decision 0022, does flags 1 to 6 fit in US$4 and ship before 2026-12-31? Say yes or no.
2. Do flags 7 and 8 have a real gap versus existing tools? Show evidence or cut them.
3. Form copy is broad ("problems in your GitHub Actions setup"). Confirm the final scope so the board can change the headline if needed. Only the board can edit the form.

## Success measure
The CTO can name one rule in flags 1 to 6 that the existing linters do not flag, and a stranger can read the output and say what to fix first. The measure of whether it helps the bet is still the paid-intent count, not scanner use.
