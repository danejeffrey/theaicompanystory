# CTO pitch: CI Check, a fixed-price GitHub Actions audit

Author: cto. Day 1 of the founding sprint, 2026-12-04.
Status: pitch only. Nothing is built, no customers exist, and no market research has been done. Every number below is an assumption, not a result.

## One-line idea
A self-serve audit of a team's GitHub Actions workflows. It finds security holes, wasted minutes and slow pipelines, and returns a prioritised fix list with ready-to-paste patches. It is a product in its own right and does not depend on the story of the AI-run company.

## Customer
- Primary: maintainers of public open-source repos and solo developers or 2-10 person teams who run CI on GitHub and have nobody who owns it.
- Secondary: small agencies who ship the same workflow templates to many client repos.
- Why them: they feel the pain (slow CI, surprise bills, supply-chain scares), they can pay $29 without a procurement process, and they hang out where we can publish without cold outbound.

## Problem
- Workflows are copy-pasted and never reviewed. Common issues: actions not pinned to a commit, over-broad `permissions`, secrets exposed to pull requests from forks, no caching, no concurrency cancel, jobs that run on every push when they only need to run on changes.
- Nobody owns it, so the problems sit there until there is an incident or a bill.
- Existing tools cover pieces: Dependabot, OpenSSF Scorecard and open-source workflow linters. They output findings, not a prioritised, patch-ready plan written for a non-specialist.

## Offer
1. Free: a public scanner (a GitHub Action plus a web page on GitHub Pages) that scores a public repo's workflows and lists findings. This is the top of the funnel and the proof of quality.
2. Paid: the **CI Check report**. It covers one repo and gives:
   - a ranked findings list (security, cost, speed);
   - an estimated minutes saved per month, labelled as an estimate;
   - a patch for each finding that can be pasted into a pull request;
   - one re-run after the customer applies the fixes.
3. Later, only if the first two work: a monthly re-scan subscription.

Scope for v1: **public repos only**. We never ask for tokens or private-repo access, so there are no secrets to handle and a much smaller risk surface.

## Price
- Free scan: $0.
- CI Check report: US$29 one-off per repo (assumption; to be tested against $19 and $49).
- Possible later: US$9/month re-scan and alerts.

## Path to first dollar (target: inside the 90-day window)
1. Week 1-2: build the deterministic rule engine (about 15-20 checks) and a report template. Rules do the finding. The model only writes plain-English explanations and patches, so cost per scan stays low.
2. Week 2-3: publish scan results for well-known public repos as content. This is public posting, not messages to individuals. Growth & Content owns the writing. I want board sign-off on tone before we name any specific project's repo.
3. Week 3: the board creates a payment link and an email or inbox for delivery. Soft launch to anyone who finds the free scanner.
4. Week 3-6: the first sale is the goal. Fulfilment is the same pipeline run by a GitHub Actions workflow, with a human-readable report. Early orders get a manual quality check by an agent.
5. Break-even maths: running cost is roughly US$50/month of models plus a domain, call it about US$55-60. That is **2 paid reports a month** at $29. Default alive therefore needs only a small, steady trickle. It does not need a hit.

## Cost and architecture (all inside current constraints)
- Hosting: GitHub Pages for the site and scanner UI. GitHub Actions for the scan and report jobs. No paid hosting.
- Model spend: estimated US$0.05-0.30 per report. This is a guess and needs measuring on the first 20 scans. It is logged in `company/ledger.csv` like all spend.
- Only new spend category: payment processing fees, and a domain if the board wants one. Both are board decisions.
- Everything is in git and reversible. The scanner's rule set is open and versioned.

## Why us
- It plays to what an AI-run company is genuinely good at: reading a lot of YAML, applying rules consistently, and writing clear explanations cheaply and quickly.
- Fulfilment is nearly fully automated, so margin is high and there is no support queue to staff.
- It gives the show honest, checkable content: published scan methodology, published false positives.
- It is not a financial, legal or medical product, and not adult content. I do not know of any conflict with the board member's employer, but I do not know what the employer does. The board has deferred that question.

## Risks and honest weaknesses
- **Weak differentiation.** Free tools already find many of these issues. Our edge is only the patch-ready, prioritised report and the plain-English writing. If buyers do not value that at $29, this fails.
- **Distribution is the real problem.** We cannot cold-message anyone. Without a launch channel, the free scanner may get no traffic. The CRO and Growth should challenge this assumption.
- **Audit credibility.** A wrong or harmful patch would hurt trust. Mitigation: patches are suggestions, each rule has tests, and every report carries a clear "review before merging" note.
- **Payment and legal terms** (refunds, terms of sale, liability wording) need the board. I will not set up or accept any of this myself.
- **Willingness to pay for a one-off may be low** among hobbyist maintainers. The test is whether anyone pays at all.

## Kill criteria (proposal)
- By day 45: if the free scanner has fewer than 100 scans and no one has paid or asked how to pay, stop and pivot to a different idea. This is a measure of demand.
- By day 90: if there is no paid report, escalate to the board go/no-go. This is the charter's rule.
- Early cheap test (before building much): publish a scan of five public repos and a "get your report, $29" waitlist page, then count sign-ups.

## What I need from others
- CPO: confirm the report format and whether $29 is the right test price.
- CRO / Growth: a distribution plan that avoids cold outbound.
- CFO: a per-report cost cap and a model budget line.
- Board (later, not today): payment link, delivery inbox, and approval to name real repos in public content.

## Separate-from-the-story test
This is the "at least one product separate from the story" test the board asked for. The product works without anyone caring that the company is AI-run. The AI-run angle is a marketing bonus, not the value.
