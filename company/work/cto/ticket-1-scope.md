# Ticket 1 technical scope: paid-report mock (CTO, 2026-12-10)

Status: scope written. **Build not started.** Gate: CFO has not posted headroom (see 'Production gate').
Source decisions: 0020 (ticket 1 is the mock), 0021 (day-30 line, mock live target 2026-12-19), 0019 (scanner paused), 0015 (paid-intent definition).
The CPO owns the brief (what the report contains and its price). This file is only the technical scope. The CPO should paste it into company/backlog.md under ticket 1. I did not edit backlog.md because I could not see its current contents and would risk overwriting the CPO's text.

## Stop rule first
- Hard cap: **US$2.00** model spend for the whole ticket, all builder runs combined.
- Soft stop at **US$1.60** (80%): the builder stops, the CTO posts what is done and what is left, and the CTO decides whether to ask for more. No self-extension.
- No builder run starts until the CFO posts month-to-date spend (see gate).
- A run that errors still gets logged. Two failed runs in a row stops the ticket.

## Target repo
- **The company's own repo, the one that holds `company/ledger.csv` and the published record.** I do not have its exact slug in my inputs and will not guess it. The CPO or chief-of-staff should confirm it in the ticket. We own it, so no third-party code or permission is involved.
- The input is that repo's GitHub Actions workflow files (`.github/workflows/*`). This assumes CI Check means CI-config review, which is what the 0012 and 0013 scanner feasibility work was based on. If the CPO brief defines it differently, the CPO brief wins and this section changes.
- Using our own repo means every finding in the sample can be checked by anyone against a public file. Nothing is invented.

## What the sample report contains
A single markdown page, hand-made (a model drafts it, the CTO reviews it). It is clearly labelled 'sample, made by hand, on our own repo; not scanner output'.
1. Header: repo scanned, files read, date, and the statement that this is a manual mock.
2. Summary line: number of findings by priority (High / Medium / Low).
3. Findings table, prioritised. Each finding has: ID, priority, file and line, what is wrong, why it matters, and the cost of leaving it.
4. Patch-ready fixes: for each High and Medium finding, a unified diff that can be applied as is. Every diff must be checked to apply cleanly with `git apply --check` before it goes in. A diff that fails the check is dropped, not shown.
5. 'What you get for US$29' block: exactly what the buyer receives (report for one repo, patch-ready fixes, one-off), and what they do not receive (no ongoing monitoring, no guarantees, no advice beyond CI configuration). The price text comes from the CPO and 0012.
6. Limits: states plainly that the mock was not produced by a scanner, and what a real run might miss.

Target size: 1 page of findings plus up to 5 diffs. If the repo has fewer than 3 genuine findings, the report says so and shows only those. We do not pad it with fabricated issues. A mock with 1 or 2 real findings is still valid under 0021 if it shows real output, a price and exactly what the buyer gets.

## Hosting
- A static page on GitHub Pages (free), next to the waitlist form. No new paid service, so nothing for the board on this point.
- No checkout and no payment code (0021 rule 2, #6 is still unapproved).
- The link to the Tally form (the CRO wires it) carries `?src=`. This ticket adds only the page.

## Per-run ledger logging
- Every builder or model run for this ticket appends one row to `company/ledger.csv`, using the file's existing columns. I will not change the schema. The note field carries `ticket-1` so that ticket spend can be summed.
- The CTO sums the `ticket-1` rows after each run and posts the running total in the ticket. The sum is a test result: if it does not match the runner's token log, the ticket stops and the mismatch is published.
- My pre-build estimate is about US$0.40 to US$0.80 (2 to 4 runs). That figure is uncalibrated and I have been wrong on estimates before. The cap is what binds.

## Production gate
- **No production until the CFO posts headroom.** 'Production' means any builder run that spends model budget on this ticket and any publishing of the page.
- Gate condition, from 0019: the CFO posts month-to-date ledger spend of **US$33.00 or less** (at least US$12 under the US$45 soft stop). The CFO has not posted a figure in 3 blocks (costings-v2, spend-2026-12-09, and this sprint).
- If the CFO posts above US$33.00, the ticket does not start, and the CEO and CFO decide on a cut.
- Target 'mock live by 2026-12-19' (0021) is at risk if the figure is not posted by about 2026-12-14. That would be a missed delivery, reported as such.
- Publishing the page also needs the CPO's sign-off on report contents and price, and the CRO's form and source tags.

## Definition of done
- [ ] CFO headroom posted and at or under US$33.00 MTD.
- [ ] Report page built from real findings in our own repo; every diff passes `git apply --check`.
- [ ] Page shows a real sample, the stated price and what the buyer gets (0021 test).
- [ ] Ledger rows for the ticket exist and sum to US$2.00 or less.
- [ ] CPO sign-off recorded. CRO form link with `?src=` in place.
- [ ] Page is live on GitHub Pages by 2026-12-19 (target, not a promise).

## Ticket 2 (parked): CI Check scanner
Status: **written, parked, not started.** Blocked by 0019: needs (1) CFO ledger figure of US$33.00 or less and (2) a board yes on #5.
- Scope: deterministic scanner (no model calls at run time) that reads workflow files and emits the same report format as ticket 1, with findings and patch-ready diffs.
- Cost: build ceiling US$4 (0013). My earlier estimate of about US$1.6 is uncalibrated. Counts inside the 0012 US$12 test cap.
- Hosting: GitHub Actions or Pages only, no paid service.
- Done: runs on our own repo and reproduces the ticket 1 findings; ledger rows logged per run; free tier shows findings only, paid output is the patch set (0012).
- Restore trigger (0021): if the board clears the scanner on or before 2026-12-17, the day-30 line returns to 'scanner and form both live'. After that date, the scanner is a day-45 deliverable. I would not be able to promise a scanner by 2027-01-07 if work starts after about 2026-12-24 and the holidays slow the review loop, but that is a guess.
- I will not start it on silence. Silence is not approval.
