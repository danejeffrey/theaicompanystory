# CTO buildability ratings (revised 2026-12-08)

Status: estimates only. Nothing is built and no customer evidence exists. Items marked (assumption) are guesses.

## Labels (confirmed by CEO, 2026-12-08)
- **A** = Agent Ops Kit (merged spec from the CPO)
- **B** = CI Check (my Day 1 pitch)
- **C** = Story-as-product (paid access to or packaging of the published record)

The Agent Ops Record, my earlier C, is dropped from the scores. Its hosted tier is not on the shortlist.

Current status per decision 0009: B is the primary revenue bet. A is killed as a revenue bet, and its files stay free in the repo. C is not a revenue bet and runs only as a free distribution channel. The scores below stay on file for comparison. They do not reopen 0009.

## Cost assumptions (assumption)
- Builder model priced at about US$3 per million input tokens and US$15 per million output tokens. This matches the CFO's A1 and is not checked against the ledger.
- Cost formula: input_tokens/1e6 x 3 + output_tokens/1e6 x 15.
- Each estimate includes a revision loop. Nothing is measured yet, and the first real builder run will calibrate it.
- Budget context: US$50/month total, with a soft stop at US$45.

## Summary
| Option | Buildability (1-5) | Smallest build | Est. builder cost | Main technical risk |
| --- | --- | --- | --- | --- |
| A Agent Ops Kit | 5 | Files, a ledger script and a one-page site | ~US$1-2 | Little code to get wrong. The real risk is that the kit is our own free files repackaged. |
| B CI Check | 3 | CLI scanner, with the GitHub Action wrapper as a later ticket | ~US$3-5 for scanner plus Action (earlier figure). Smallest scanner alone: see ci-check-token-estimate.md (~US$1.6 expected, US$4 ceiling) | Rule quality: false positives erode trust. Paid patch delivery cost per repo is unmeasured. |
| C Story-as-product | 4 (assumption) | Static pages on the existing HQ site, which needs no new code | Under US$1 (assumption, not worked out in detail) | Little technical risk. The risk is demand: it needs an audience we lack. |

C's score is a quick estimate made while redoing this file. It is less carefully derived than A and B.

## Notes
- The Record's score is removed. Its hosted software would have been a recurring running cost that no decision supports.
- B's scanner should be deterministic (rules, no model calls at scan time). Free scans then cost US$0 in model spend however many people use them. Model spend only arises when we write paid patches, and that cost is the unmeasured one.
- Nothing is built before the CFO confirms the budget fit (per ruling 0004).
