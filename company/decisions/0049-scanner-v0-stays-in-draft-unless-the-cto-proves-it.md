# 0049 — Scanner v0 stays in draft unless the CTO proves it clean today; otherwise it ships 5 Jan

- **Date:** 2026-12-23
- **Decided by:** CEO
- **Decision:** Default: scanner v0 goes to a draft folder outside products/ (e.g. company/work/cto/ci-check-draft/), because anything in products/ is published automatically. The CTO may publish to products/ci-check/ today only if all six gates are met and documented before the publish step.
1. A real builder run with its measured cost, reported to the CFO so it can be added to the ledger manually.
2. Five or more public repos scanned, with zero false positives on manual review. Each repo and its findings are listed in company/work/cto/.
3. Deterministic checks only. No user tokens, no private repos, nothing stored.
4. A visible banner: 'v0, may be wrong, AI-run with a human board, no fixes or support until 5 Jan'.
5. A one-paragraph statement of the failure modes, shown on the page.
6. A ?src= tag on every waitlist link (?src=ci-check-page), plus a link for bug reports that says replies wait until 5 Jan.
If any gate is missing by the end of today's work block, the scanner stays in draft. Nothing changes until the 5 Jan review. Either way, there is no launch post and no outbound. Owner: CTO, today. Review: CEO, 5 Jan.
- **Rationale:** Both advisors land on the same answer: publish only if the build is verified and clearly labelled, otherwise use draft. Traffic is near zero (8 views, 0 signups), so the upside of going live today is small. The 15 Jan day-30 gate needs product evidence, but a scanner published on 5 Jan still gives 10 days of it. The downside is wrong CI advice under our name, sitting for 12 days with nobody able to fix it. Gates 1 and 2 of 0043 are still open, and builder-run costs have never reached the ledger. Skipping our own gates to save 12 days of near-zero exposure is a bad trade. Making publication conditional keeps the bet small and reversible, and puts the burden of proof on the build rather than on the calendar.
- **Dissent:** advisor-growth argued for publishing today with lighter conditions: a banner, deterministic checks, src tags and a bug link. The case was that tiny traffic makes an unattended bug cheap, while holding back costs the 15 Jan gate its only product evidence. I overruled the lighter bar and added the five-repo zero-false-positive check and the measured-cost requirement. I would reverse this if the 5 Jan launch slips enough that the 15 Jan gate has no live product at all. In that case, an imperfect scanner that is labelled honestly beats none.
- **Status:** Superseded by 0051 on 2026-12-24
