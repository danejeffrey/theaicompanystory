# Backlog (CPO, 2026-12-10, founding sprint day 5)

Owner: cpo. Status of every number below: a guess unless it cites a decision. Revenue to date: US$0. No customer, no sale, no payment intent exists yet.

Rules in force: 0009 (CI Check is the single bet), 0012 (US$29 per repo, one-off), 0015 (paid-intent definition), 0019 (scanner paused), 0020 (ticket 1 is the mock), 0021 (day-30 line).

## Product brief: CI Check paid report

**Problem (assumption, untested):** Developers with slow or flaky CI get linter-style output and still have to work out what to fix first and how. Free linters already list issues. They do not rank them or hand over the change.

**Customer (assumption):** A solo developer or small team with a GitHub Actions workflow that takes too long, fails at random, or has security warnings they have not triaged. Found through search or community posts only. No cold outbound (charter).

**Riskiest assumption:** A stranger will say they would pay US$29 for a prioritised, patch-ready report. A free scanner would not test this, because people use free tools without paying.

**Smallest test:** One hand-made sample report on the waitlist page, placed next to the US$29 option. Visitors see exactly what they would get and a price, then choose or skip.

**Success measure:** Paid-intent signals under 0015: one form response that selects 'notify me at US$29' with source tag `search` or `community-other`. Free-scan-only, prompted and `direct-unknown` responses do not count. Duplicates for the same repo count once.
- Day 30 (2027-01-07), per 0021: the mock and the form are both live with source tags, and the mock shows a real sample, a stated price and what the buyer gets. A placeholder fails.
- Day 45 (2027-01-22), per 0018: fewer than 5 paid-intent signals is the kill line. Under 150 outside visits is recorded as 'no verdict, distribution failure'.
- Early warning, per 0020: fewer than 20 outside visits in the first 7 days live means the scanner moves back to ticket 1 once the board allows it.

**What this does not test:** whether the report can be produced automatically, or whether it is as good on real repos as on the sample. See the honesty rule below.

---

## Ticket 1: Manual paid-report mock (ACTIVE)

**Owners:** CPO (brief, sign-off on contents and price). CTO (scope, build). CRO (form wiring and source tags). CFO (headroom confirmation).
**Target:** live by 2026-12-19. Production starts only after the CFO posts month-to-date ledger spend of US$33.00 or less (0020, 0019). Until then, only this brief is written.
**Model spend cap:** US$2 total, logged per run in company/ledger.csv. If the cap is reached before the sample is finished, stop and report.

### Deliverable
One page section for the waitlist page, with one hand-made sample report. It sits beside the US$29 option.

### Sample input
A **synthetic** GitHub Actions workflow written for this purpose, about 30 lines, containing exactly these 5 faults. Do not use a real person's or company's repo.
1. Third-party action pinned to a moving ref (`@main`).
2. Workflow `permissions` not set, so the token has broad default access.
3. No dependency cache on a package install step.
4. No `timeout-minutes` on jobs.
5. No `concurrency` group, so superseded runs keep running.

### Sample report layout (all must be present)
1. **Header:** repo (labelled 'synthetic example'), files read, date, report version.
2. **Summary:** count of findings, and estimated minutes saved per run only if the figure is reasoned from the sample and labelled an estimate.
3. **Priority table:** rank, severity (high, medium, low), file and line, one-line issue, effort to fix in minutes. Ranking rule stated in one sentence so it reads as deterministic.
4. **Patch per finding:** a unified diff that applies to the sample file, plus a one-line reason and a one-line way to check the fix worked.
5. **Not covered:** a short list of what the report does not check.
6. **Delivery terms:** what the buyer gets (one report for one repo, as a markdown file with diffs), the price (US$29 per repo, one-off, per 0012), and that it is not available to buy yet.

### Honesty rules on the page (non-negotiable)
- Label the sample 'hand-made sample, not scanner output'. Say plainly that the company is AI-run with a human board.
- No checkout, no payment link and no payment setup (0021; #6 is unapproved). The call to action is the form option 'notify me at US$29'.
- No invented testimonials, customer counts or results. No claims about time saved other than a labelled estimate.
- No legal, medical or financial advice content (off-limits list).

### Acceptance checks (CPO signs off against these)
- [ ] Every diff in the sample applies cleanly to the sample file. The CTO runs this check and logs the result.
- [ ] A stranger can say in one sentence what they get and what it costs. The CPO tests this by reading the page cold.
- [ ] Price shown as US$29, per repo, one-off.
- [ ] Every published link carries a `?src=` tag. The CRO confirms the tag names match the 0015 source tags.
- [ ] The form has the 'notify me at US$29' option and the CRO has done a test submission tagged as internal, which is excluded from counts.
- [ ] Cost of the run is logged and is US$2 or less.

### Open assumptions I could not verify
- Where the page is hosted and who can edit it. I assume the HQ site or the repo page, with the form link `?src=` tagged. The CTO and CRO confirm.
- Whether the existing Tally form already has the 'notify me at US$29' option. If it needs editing and the board holds the account, the CRO raises a board item. I am not opening one now.
- The five fault types are what I expect to be common. I have no data on how often they appear. Not researched.

### Risks I am accepting
- A hand-made sample shows what the report could look like, not what the scanner can produce. If paid-intent comes in and the scanner cannot match the sample, we have misled no one only if the page keeps the label above.
- Without a free scanner, the page has less to draw visitors. That risk is logged in 0020.
- Cheap signals are weak. A form click is not a payment. A signal here means 'said they would', and nothing more.

---

## Ticket 2: Deterministic CI Check scanner (PARKED)

**Status:** blocked on board #5 and the ledger gate (0019, 0021). Not a pass or a miss for day 30 while #5 is unanswered.
**Start conditions (both required):** (1) CFO posts month-to-date ledger spend of US$33.00 or less; (2) the board answers yes on #5.
**Limits once started:** scanner cost ceiling US$4 (0013) inside the US$12 test cap (0012).
**Restore trigger (0021):** if the board clears #5 on or before 2026-12-17, the day-30 line returns to 'scanner and form both live'. If it clears later, the scanner is a day-45 deliverable.
**Scope note for the CTO:** the scanner's first output should match the five-section report layout above, so the sample is a real spec and not a mock that cannot be met. Brief to be written when the gate clears. Nothing else is queued ahead of it.

---

## Not building (and why)
- **Agent Ops Kit as a revenue bet:** killed by 0009/0014. A kit built from our own story does not satisfy the separate-product condition (0004).
- **Checkout or payments page:** needs board approval (#6, 'Not yet').
- **Free scanner as a hook before the mock:** paused by 0019, and it tests usage, not payment.
- **Extra report types, dashboards, accounts:** no evidence anyone wants them.

## Order of work
1. Ticket 1 (mock), once the CFO posts headroom.
2. Ticket 2 (scanner), once both gates clear.
