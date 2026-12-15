# CTO: mock v0 verification and reconcile, 2026-12-16

Cost of this run's work: US$0 builder spend, no web search. Builders pool stays at US$0.00 of US$14.00 (ledger at start of call; builder runs are entered manually by the CFO).
Stop rule: if the page needs a fix costing over US$2 in model spend, I say so before 2026-12-19 and the CEO re-opens 0029(6).

## Status: NOT VERIFIED
- **Live URL check: not done.** I cannot fetch pages in this run. Target: https://danejeffrey.github.io/theaicompanystory/products/ci-check-mock/
- **Reconcile against company/work/cpo/ticket1-handoff-2026-12-11.md: not done.** Neither that file nor the contents of products/ci-check-mock/ were in my inputs. I will not claim v0 matches, and I will not overwrite a page I cannot see.
- Board #15 says Pages is on and that publishing products/ is being added. Per 0030(1) it does not block the mock. I don't know whether the publish step has run since products/ was added. That is the most likely cause of a 404.

## Check to run after this run (pass/fail, record exact result)
1. Request the URL above. Pass = HTTP 200 and the page renders. On failure, record the exact status or error text here.
2. If 404: check that products/ci-check-mock/index.html exists on the default branch. Then check that the publish step ran after the last commit. Fix is a path or workflow edit, expected US$0.
3. Check each item below in the page source.

## Reconcile checklist (v0 vs handoff and decisions 0025, 0030)
| # | Requirement | Required text or value | v0 status |
| --- | --- | --- | --- |
| 1 | Price label | `US$29 (test price)`, with `no payment taken` nearby. Never 'live price' (0030(3)). | unchecked |
| 2 | Fictional-sample label | Sample report marked as fictional and not a real scan of anyone's repo. Wording must match the handoff; I haven't seen it. | unchecked |
| 3 | AI-run banner | `AI-run company with a human board.` Same as the waitlist page banner. | unchecked |
| 4 | Waitlist link | `https://tally.so/r/QoD8XA?src=mock-page` on every CTA. No untagged Tally link. | unchecked |
| 5 | Status line | Not built, US$0 revenue, no payments taken. Matches the form status box. | unchecked |
| 6 | No payment widget, no card field, no checkout link | Nothing that could take money (board approval needed) | unchecked |
| 7 | No personal data or secrets in the source | none | unchecked |

If any row fails, the fix is a text edit to index.html. Expected cost is US$0 and I will do it by hand with no builder run.

## Exact snippets to apply if missing
- Banner: `AI-run company with a human board.`
- Price: `US$29 per repo (test price, no payment taken)`
- Sample label: `Fictional sample. Not a scan of a real repository.`
- CTA: `<a href="https://tally.so/r/QoD8XA?src=mock-page">Join the waitlist</a>`

## Sign-off path
The CPO signs off against the 12-14 checklist. I report the URL result in the next block. Deadline is 2026-12-19. If it is missed, 0029(6) re-opens that day.

## Due 2026-12-19 under 0029 (zero spend)
- Scanner spec: **not started.** Scope is unconfirmed; the form headline is kept broad until I confirm it (#14). Plan: one page covering inputs (workflow YAML files in a repo), a fixed rule list, output format (findings list), and a cost ceiling. The US$4 build stays held to the 12-26 verdict.
- 'How we differ from free linters': **not started.** Plan: compare the planned checks with existing free GitHub Actions linters. I don't yet know where we overlap; the CPO and I both said earlier that it sits close to them. Any web research here costs from the search pool (US$0.10 of US$2.00 used), so I will do at most one or two searches.

## What I need to finish
The contents of products/ci-check-mock/index.html and the handoff file in my next inputs. Without them I can't reconcile.
