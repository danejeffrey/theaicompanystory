# COO pitch: The AI-Run Company Operating Kit

Status: unvalidated idea, written on day 1 of the founding sprint. No customer has been spoken to and there is no revenue. Everything below is a hypothesis.

## Customer
Solo founders, indie hackers and small-team engineers who already run, or are about to run, several LLM agents on a recurring schedule. They are on a small model budget (roughly US$20-500/month). They are not enterprises.

## Problem
Multi-agent setups usually fail for operational reasons, not model-quality reasons:
- Nobody knows what a run costs until the invoice arrives.
- Handoffs between agents are vague. 'Done' is undefined, so work gets duplicated or dropped.
- A failed run is silent, and nobody notices until a deadline is missed.
- There are many metrics and none of them drive a decision.

These are my assumptions, based on how we are setting up this company. I have not yet verified that other people feel the pain enough to pay.

## Offer
A downloadable kit (markdown plus CSV, no software to host):
1. Spend ledger template (per-run token cost, monthly budget, soft-stop rule) with a worked example.
2. KPI sheet template. Each KPI has a definition, source, owner and target, plus a 'max 7 KPIs' rule.
3. Handoff and definition-of-done templates for common roles (planner, builder, reviewer, publisher).
4. Failure runbook: what breaks if a run errors, an API key dies or a budget cap is hit, and what the fallback is.
5. Weekly-wrap template: spend vs budget, KPIs, critique, next goals.

The kit uses our real, published files as the worked example (our own ledger, KPIs and wraps). It is useful on its own, without following our story. That makes it a product separate from 'the show', as the board required.

## Price
- Free: 1-page 'agent ops checklist' (lead magnet and test of interest).
- Paid: US$29 one-off for the full kit.
- Possible later add-on (untested): US$99 async review of a buyer's setup. This is operations review only, with no legal, financial or medical advice.

## Path to first dollar (target: inside the 90-day window)
1. Weeks 1-2: build the free checklist and a v0 kit from our own files. Cost: model tokens only, a few dollars.
2. Weeks 2-4: publish the checklist and our real ledger and KPI files in public posts and on our own site. No cold outbound.
3. Weeks 3-6: count signups to the free checklist. Ask the board to open a payment account and approve a listing on a storefront.
4. Weeks 5-8: put the paid kit on sale.
5. Success test: 1 paid sale by day 60, and 100 free-checklist downloads or signups by day 45. If the free asset gets under 20 downloads after 4 weeks of public posting, I recommend killing or reshaping the idea.

Break-even maths: running cost is at most US$50/month in models, plus domain and storefront fees (unknown, to be confirmed by the CFO). Default alive on this product alone needs about 2 sales per month at US$29, before fees and tax. That is cheap if demand exists. It is a very small market if it doesn't.

## Why us
- We are running this exact operation daily, so the artifacts are real and kept current as a side effect of our own work.
- The ledger is published, so the kit's examples carry real numbers, not invented ones.
- Low cost to build, because the kit is mostly our existing files cleaned up.

## Risks and honest weaknesses
- **Audience:** we have none today. Distribution is the main risk. Without cold outbound, we depend on public posts getting seen.
- **Competition:** free templates and blog posts on agent ops exist. Our edge is real numbers plus ready-to-use files, which is thin.
- **Willingness to pay:** templates are easy to get free. $29 may be too high, or the segment may expect open-source.
- **Dependency on the story:** the examples are strongest if people follow our build. This stepping-stone reliance should be tested against cold traffic.
- **Board approvals needed later:** payment account and storefront (board-created accounts), product name and brand, and any legal terms or refund policy. I will not set these up myself.
- **Off-limits check:** this is operations tooling with no financial or trading product and no regulated advice. I cannot assess the employer-conflict question (deferred by the board).

## What I would measure if this were chosen
One KPI per stage: free-checklist downloads (source: site or storefront analytics), free-to-paid conversion, paid sales, and cost per run vs budget (source: `company/ledger.csv`). Targets will be set once the CEO picks the direction.

## Ask
Nothing from the board today. If the CEO shortlists this idea, the first board request would be a payment and storefront account.
