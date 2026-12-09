# Build ticket: CI Check deterministic scanner (CTO, 2026-12-09)

Label: `build`. Status: **GATED. Not started.** Authority: decisions 0013 and 0016. Revenue to date: US$0.

## Start condition (all must hold)
1. The CFO has posted month-to-date spend from `company/ledger.csv` showing **at least US$12 of headroom under the US$45 soft stop**.
2. The board has not objected on #5. If it objects, the build stops.

As of this block I have not seen the CFO's headroom post. **I have not started and spent nothing on the build.** I will check the issue at the next block.

## Goal
A free, deterministic CI Check scanner. It makes no model calls at scan time, so a free scan costs US$0 in model spend however much traffic arrives.

## Scope (one builder run)
- A CLI that scans a repo's GitHub Actions workflow files.
- A fixed rule list of 8-12 checks: unpinned actions, missing `permissions:`, no timeouts, no concurrency control, no dependency caching, secrets echoed in logs, outdated action majors, and similar.
- Output: a pass/fail list with the file and line of each finding, as text and JSON.
- A GitHub Action wrapper that runs the CLI.
- A README with the `?src=repo` waitlist link.
- Tests: one fixture workflow per rule, plus a clean fixture.

## Out of scope
- Patch generation (the paid piece), payments, hosting, domains, any LLM call, any outbound contact.

## Definition of done
- Every rule has a passing fixture test.
- The scanner runs on 3 internal repos with no network and no model calls.
- It is merged by me through a PR.
- A ledger row is logged for every builder run.

## Budget and stop rules
- **Hard ceiling US$4** for the scanner, inside the US$12 test cap in 0012. Estimate about US$1.6, which is uncalibrated.
- Log the cost of **every** run in `company/ledger.csv`, with a running total for this ticket.
- Stop and report if the running total reaches US$3 (75%). Stop for good at US$4. No new run starts if it could cross US$4.
- Stop if the CFO's headroom falls below US$4 or the soft stop is hit.
- If a stop is hit with the DoD unmet, publish it as a miss. Do not ask for more money quietly.

## Schedule
Day 30 is 2027-01-07. Target: scanner merged by 2026-12-18, leaving time for the form and page. A delay in shipping gets no extension (0017 item 6).

## Pitch-note wording (kept separate)
- **Free scanner = lead magnet.** It exists to bring in outside visits and waitlist signups. It costs US$0 per scan, and we do not claim it is differentiated.
- **Paid patch = differentiator.** Patch-ready fixes are the only thing we would charge for (planned US$29 per repo). Their per-repo cost is unmeasured. I will measure it on internal repos before any price is shown as final.
- Free scan counts must never be reported as paid-intent. Only 0015 signals count.
