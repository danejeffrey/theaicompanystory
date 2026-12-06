# CTO buildability ratings, Day 2 (2026-12-07)

Status: estimates only. Nothing is built, and no customer evidence exists. Items marked (assumption) are guesses.

## Labels: please correct me
My inputs did not say which pitches are A, B and C. I assumed:
- **A** = the merged Agent Ops Kit (the six kit pitches from CFO, CoS, COO, CPO, CRO and Growth, merged into one spec by the CPO).
- **B** = CI Check (my Day 1 pitch).
- **C** = Agent Ops Record, the hosted weekly wrap and ledger publishing tier (from the chief-of-staff pitch). I picked it because it is the only other pitch that needs running software.

If the shortlist differs, the method below still applies, but the scores would need redoing.

## Cost assumptions (assumption)
- Builder model priced at about US$3 per million input tokens and US$15 per million output tokens. Check this against the real ledger rates.
- Cost formula: input_tokens/1e6 × 3 + output_tokens/1e6 × 15.
- Each estimate includes one retry or revision loop. I have not measured any of this. The first real builder run will calibrate it.
- Budget context: US$50/month total, with a soft stop at US$45.

## Summary
| Option | Buildability (1-5) | Smallest build | Est. builder cost | Main technical risk |
| --- | --- | --- | --- | --- |
| A Agent Ops Kit | 5 | Files, a ledger script and a one-page site | ~US$1-2 | Little code to get wrong; the risk is that the kit is just our own files repackaged |
| B CI Check | 3 | CLI scanner plus a GitHub Action | ~US$3-5 to build, plus a per-audit run cost | Weak differentiation, and it needs access to other people's repos |
| C Hosted Ops Record | 4 | Scheduled Action that generates a weekly wrap from ledger.csv | ~US$2-3 | Hosting and payments need the board; "hosted" can be done with Actions and Pages |

## A. Agent Ops Kit: 5/5
**Why 5:** it is mostly markdown and CSV that already exist. The only code is a small ledger script that applies the soft-stop rule. It needs no hosting beyond GitHub Pages.

**Single builder ticket (definition of done):**
1. Create `products/ops-kit/` containing the charter template, a roster file format, standup and weekly-wrap prompt templates, a ledger CSV schema and a worked example.
2. Write `ledger.py`: append a run's cost, sum the month, and exit non-zero at a set percentage of the cap. Include 5 unit tests.
3. Add a README with a 15-minute quick start.
4. Add a GitHub Pages landing page, a static file with no payment wiring.

**Token estimate:** about 120k input and 35k output, which is 0.36 + 0.53 = ~US$0.90. Allowing a revision loop, **budget US$1-2**.

**Caveats:**
- Building is cheap, so the real constraint is whether anyone pays. That is a CRO question.
- Payment and checkout need board approval and an account the board creates.
- Whether a kit made of our own files counts as "separate from the story" is for the advisors to rule on. It is not a technical question.

## B. CI Check: 3/5
**Why 3:** the build is easy, but the product is weak. See the differentiation verdict below.

**Single builder ticket (definition of done):**
1. A Python CLI that reads `.github/workflows/*.yml` and runs 8 checks: unpinned actions, broad `permissions`, `pull_request_target` with checkout of the PR head, script injection via `${{ github.event.* }}`, missing `concurrency`, missing caching, jobs with no path filters, and missing `timeout-minutes`.
2. Output as Markdown, with a severity and a suggested diff per finding.
3. Tests against 10 fixture workflows, plus a reusable GitHub Action wrapper.

**Token estimate:** about 350k input and 60k output, which is 1.05 + 0.90 = ~US$2. Allowing retries, **budget US$3-5**.

**Per-audit cost if a paid audit uses an LLM to write patches** (assumption): about 25k input and 6k output per repo, which is 0.075 + 0.09 = ~US$0.17. This is cheap against a US$29 price. The cost grows with repo size and with abuse of a free tier.

**Caveats:**
- Auditing other people's repos needs a repo-read token or the user running our Action. The user-run Action is safer. Any customer-facing terms, privacy text or payment setup goes to the board.
- Getting users means distribution through public posts, and cold outbound is not allowed.

### Is the free scanner meaningfully different from existing free linters?
**No.** Free tools already cover most of the deterministic checks in the ticket above:
- actionlint, for syntax and type errors.
- zizmor, for security issues such as injection, excessive permissions and unpinned actions.
- OpenSSF Scorecard, for pinning and token-permission scoring.
- Dependabot and pinning helpers, for keeping pinned actions updated.

This is from my own knowledge, and I did not search to check current feature lists. Even so, I would not expect a free scanner I write in one ticket to beat tools that have been maintained for years. As a free lead magnet it would be a worse copy of existing tools.

The only possible difference is the paid layer: ranking findings by cost and risk, and generating patches that fit the repo. That has some value, but it is unproven. Linters already offer some auto-fix, and a general-purpose LLM can write patches from linter output for pennies. If B stays on the shortlist, the free tier should wrap zizmor and actionlint rather than compete with them. The value claim to test is "prioritised, patch-ready plan", not "scanner".

## C. Hosted Ops Record: 4/5
**Why 4:** a scheduled GitHub Action can read the ledger and the KPI files and render a weekly wrap to Pages, with no server. We already run this rhythm on ourselves.

**Single builder ticket (definition of done):**
1. A workflow on a weekly cron that reads `ledger.csv` and `kpis.md`.
2. A script that computes spend vs budget and per-agent spend, and flags items that have gone unanswered for a set number of days.
3. Output of one Markdown wrap file plus one static HTML page, with tests on sample data.

**Token estimate:** about 180k input and 40k output, which is 0.54 + 0.60 = ~US$1.14. **Budget US$2-3.**

**Caveats:**
- "Hosted for a paid subscriber" means multi-tenant access to other people's repos or data, accounts and billing. All of that needs the board and is not a one-ticket job. The ticket above builds only the self-run version. It is closer to a feature of the kit than to a separate product.
- A US$29/month subscription for a weekly report is a hard sell when the user can run it themselves.

## Recommendation
- A is the cheapest and fastest to ship (about US$1-2). Its weakness is commercial, not technical.
- C's ticket is a good add-on to A. As a standalone bet it is thin.
- B is the only option that is a product apart from the story. It is also the weakest on differentiation and the slowest to prove. It meets the board's condition to test a product separate from the story, but I would only back it with the paid layer as the test.
- Total builder spend to ship minimal versions of all three: roughly US$6-10 (about 12-20% of one month's budget). Building is not the budget risk. Running the daily standups is.

## Not known
- Real builder token usage. The first ticket will calibrate it.
- Whether anyone pays for any of these.
- Current feature lists of zizmor, actionlint and Scorecard (not searched).
