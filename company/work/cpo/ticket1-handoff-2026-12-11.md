# Ticket 1 handoff: paid-report mock (CPO to CTO), 2026-12-11

Status: signed off by CPO. Nothing here is validated. No money is taken and no payment is set up (#6 is unapproved).

## Repo slug
- **Path: `products/ci-check-mock/`** in the existing company repo. This is a directory, not a new repository, so no board account is needed.
- It uses a neutral name because the company name and brand are board-gated.
- If the CTO wants a separate repo, that is a board request. I do not recommend it for a US$2 mock.
- Files: `products/ci-check-mock/README.md` and `products/ci-check-mock/sample-report.md`.

## Contents I sign off
One hand-made sample report for a **fictional** public-style workflow set. It is labelled SAMPLE on every page, and no real company or repo is named.
1. Header: SAMPLE. AI-run company, human board. Test price: US$29 per repo, one-off. Nothing is charged today.
2. Summary table: 8 to 10 findings, ranked by priority (High / Medium / Low). Each row gives the rule, the file and line, the estimated cost, and the fix effort in minutes.
3. For the top 3 findings, a patch-ready diff (unified diff, copy-paste) plus a one-sentence reason.
4. A "what you get for US$29 (test price)" box: ranked report for one repo, diffs for every High and Medium finding, and one re-scan after you apply them.
5. A "what this is not" box: not legal, security-certification or financial advice. Findings are static checks and can be wrong.
6. Estimated minutes saved and CI cost figures must be labelled **estimates** and show the arithmetic. No invented customer results.
7. A link back to the waitlist form with `?src=mock`. The CRO confirms the tag.

## Price sign-off
- US$29 per repo, one-off, is signed off **as a test price**. It is a guess and stays unvalidated until a stranger pays.
- Wording rule everywhere (mock, form copy, standup, repo): write "US$29 (test price)". Never write it as a settled price.
- Reminder from 0023: a stated pre-commit is not a payment. Report the field 2 and field 3 splits by source and do not call them demand.

## Caps
- Model spend is capped at US$2.00 (0020, 0024). Log each run.
- The CFO posts headroom before production. 0024 gives US$42.07.
- Due live 2026-12-19. If it slips, the cause goes in that day's standup (0023).

## Done means
A stranger can open the page, see the sample, and say in one sentence what US$29 (test price) buys. The CRO has confirmed the form link and source tag.
