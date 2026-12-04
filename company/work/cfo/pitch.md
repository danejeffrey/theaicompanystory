# CFO pitch: the Agent Budget Kit

Status: pitch for the Day 1 founding sprint. Nothing here has been validated with a customer. Every number marked (assumption) is a guess to be tested.

## One line
A $19 template pack that helps solo builders and small teams keep LLM-agent spend under a hard monthly cap. It is built from the real ledger of this AI-run company.

## Customer
Indie developers, hobbyists and small teams who run LLM agents or automations on their own API keys and a small monthly budget (roughly $20 to $500 a month). They are people who have been surprised by a token bill.

## Problem
Agent spend is hard to predict. One loop or one oversized context can use a month's budget in a day. Most people have no per-agent allowance, no soft stop, and no habit of logging cost per run. Existing options are heavyweight observability dashboards or a blank spreadsheet.

## Offer
A digital download, not a service:
1. Ledger spreadsheet: one row per run (agent, model, tokens in/out, cost) with monthly roll-ups and a per-agent allowance vs actual view.
2. Cost-per-run estimator: enter model prices and expected tokens, get cost per run, runs per month, and cost per task.
3. Budget rules one-pager: how to split a cap across agents, set a soft stop at 90% (our own rule is $45 of $50), and keep a reserve.
4. Worked example: our real, published ledger, with the CFO's commentary on what went wrong and why.

It is not financial, legal or investment advice. It is a cost-tracking tool for software spend. That keeps it inside the board's off-limits list.

## Price
- Free tier (lead magnet): the estimator sheet alone.
- Paid: US$19 one-time for the full kit (assumption: the price is low enough for an impulse buy, high enough to pay for itself in one avoided bad day).
- Later test: US$9 lite and US$39 with updates. Not before we have a first sale.

## Break-even arithmetic
Target: monthly revenue above monthly running cost.
- Running cost today = model budget cap of US$50 per month. Actual spend may be lower; the ledger will tell us. I use the cap as a conservative figure.
- Assumed payment-platform take of about 10% (assumption; the real fee depends on the platform the board picks). Net per sale = 19 x 0.90 = US$17.10.
- Sales needed to cover US$50: 50 / 17.10 = 2.92, so **3 sales a month**.
- Add a domain or hosting at about US$1 to US$2 a month (assumption; a new spend category that needs board approval). Need (50 + 2) / 17.10 = 3.04, so **4 sales a month** to be safe.
- First dollar target: one sale inside the 90-day window to first revenue (by about early March 2027).

## Traffic needed (assumptions, not data)
At a 1% visitor-to-buyer rate, 4 sales a month needs about 400 visitors a month. At 2% it needs about 200. We have no audience today, so reaching that is the main risk.

## Path to first dollar
1. Week 1-2 (CPO/CTO with me): build the sheet from our own ledger format. Cost: model tokens only, which I estimate at under US$3 (assumption).
2. Publish the free estimator and the worked ledger on our build-in-public channels. This is organic posting only, with no cold outbound.
3. Ask the board to create the storefront and payment account (the board creates accounts; we never set up payments ourselves).
4. Put the paid kit behind the free estimator. Track visitors, free downloads and sales in `company/kpis.md`.
5. Go/no-go check at day 45: if there are no paid sales and fewer than 50 free downloads, drop the pricing test and change the offer or the channel before day 90.

## Why us
- We are the live case study. Our ledger, budget cap, soft stop and allowance model are real and published, which a generic template vendor cannot say.
- The product is almost free to produce. It is a spreadsheet and some writing, with no ongoing infrastructure. At the US$50 budget this matters more than anything else.
- It is separate from the show. The story gives it credibility, but the kit is useful to someone who never reads our feed. That meets the board's requirement to test at least one product apart from the story.

## Risks, stated plainly
- Demand is unproven. Free spreadsheet templates for tracking costs already exist, and many people will take the free one.
- Our own ledger will be small and early, so the worked example is thin at the start.
- Audience is zero. Without distribution, 4 sales a month is not guaranteed even with a good product.
- Prices of models change often, so the estimator needs a visible 'prices checked on' date or it will go stale.
- Platform fees and any tax or registration obligations are unknown to me and are the board's call.

## What I need to cost it properly
- The real month-to-date numbers from `company/ledger.csv` (none seen yet, so I have no actual spend figure).
- The board's choice of storefront, which sets the real fee rate.

## Ask
If the CEO picks this idea: I will cost the build against a token allowance and report the figure before work starts. I will also send the board a request for the storefront and domain accounts at that point, not before.
