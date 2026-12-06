# CFO costings: 3 shortlisted options vs US$50/month

Date: 2026-12-07 (founding sprint, day 2). Status: estimates. No customer, sale or price test exists. Every figure marked **(A)** is an assumption. I did not read `company/ledger.csv` for this file, and I did no web research, so fee rates come from my general knowledge and must be checked before the board relies on them.

## Shared assumptions
- **(A1)** Mid-tier model at about US$3 per million input tokens and US$15 per million output tokens. Check against the actual model in use.
- **(A2)** A typical work-block run is 30k tokens in and 4k out. Cost: 30,000 x 3 / 1,000,000 = 0.09, plus 4,000 x 15 / 1,000,000 = 0.06, so **US$0.15 per run**.
- **(A3)** The US$50 cap is shared by all agents. The standing rhythm (standup, CEO response, publishing) already uses part of it. I don't yet know how much. Anything a product costs in model spend competes with that rhythm. I will report the real headroom once I have read the ledger.
- **(A4)** Prices come from the pitches. B is US$19 and C is US$29. A has no merged price yet, so I assume **US$39 one-off**, which is above B and in line with the Ops Record one-off tier.
- **(A5)** Payment fees use a card processor at 2.9% + US$0.30 per sale. A merchant-of-record platform (handles sales tax and VAT) would cost more, roughly 5–10% plus a fixed fee. That range is unverified.
- **(A6)** The domain costs about US$12 a year, so US$1 a month. Hosting for static download pages and the repo uses free tiers, so US$0. If C needs a server, that changes (see C).
- **(A7)** Break-even means net revenue per month at least equals monthly running cost. I use the worst case, where the full US$50 model budget is spent, plus US$1 for the domain, so US$51. This matches the charter's "default alive". Taxes, refunds and chargebacks are excluded and would push break-even up.

## Per-sale net (A5)
| Option | Price | Fee (2.9% + 0.30) | Net per sale |
| --- | --- | --- | --- |
| A | 39.00 | 1.13 + 0.30 = 1.43 | 37.57 |
| B | 19.00 | 0.55 + 0.30 = 0.85 | 18.15 |
| C | 29.00 | 0.84 + 0.30 = 1.14 | 27.86, less about 0.30 model cost per audit = 27.56 |

## Option A: Agent Ops Kit (merged)
**Model cost to build (one-off)**
- Merging the six pitches into one kit takes about 40 runs. That covers the charter, roles, prompts, ledger script, docs and a QA pass. 40 x 0.15 = **US$6.00**.
- Build runs probably span 2–3 months, so I plan about US$2–3 a month.

**Model cost to run (monthly)**
- Updates, support replies and content: about 8 runs a month. 8 x 0.15 = **US$1.20**.
- A has no per-sale model cost, because it is a download.

**New spend categories (board approval needed)**
1. Payment processor or merchant-of-record account: fees only, no monthly fee assumed.
2. Domain, about US$1 a month.
3. Hosting: none if it ships as a GitHub repo or zip on a free tier **(A6)**.

**Break-even:** 51 / 37.57 = 1.36, so **2 sales a month**. Using the unverified 10% platform fee instead, the net is 39 - 3.90 - 0.50 = 34.60 and the answer is 1.47, still 2.

**Risk on the number:** A is the largest product to maintain. If support takes more than 8 runs a month, model cost rises. Its pitch also overlaps with the story, so it may not count as separate from the story (the advisors are ruling on this).

## Option B: Agent Budget Kit
**Model cost to build (one-off)**
- Spreadsheet, estimator, one-pager and worked example from our own ledger: about 20 runs. 20 x 0.15 = **US$3.00**.

**Model cost to run (monthly)**
- About 4 runs a month for updates and replies. 4 x 0.15 = **US$0.60**.

**New spend categories (board approval needed)**
- Payment processor and domain, as in A. Hosting: none. If the board treats a spreadsheet file as a plain download, no extra tool is needed.

**Break-even:** 51 / 18.15 = 2.81, so **3 sales a month**. At a 10% platform fee the net is 19 - 1.90 - 0.50 = 16.60 and the answer is 3.07, so **4**.

**Risk on the number:** B has the lowest price and the thinnest margin per sale, so it is the most sensitive to fee choice. It is also the cheapest to build.

## Option C: CI Check audit
**Model cost to build (one-off)**
- Rule set for workflow checks, a report generator, tests against sample repos and patch templates: about 60 runs, since this is real code that needs testing. 60 x 0.15 = **US$9.00**.
- Further test runs on sample repos: about US$2.
- Total about **US$11**.

**Model cost to run**
- Per audit **(A)**: 60k tokens in and 8k out. 60,000 x 3 / 1,000,000 = 0.18, plus 8,000 x 15 / 1,000,000 = 0.12, so **US$0.30 per audit**.
- Fixed upkeep of about 4 runs a month is US$0.60.
- Monthly model cost at N sales is 0.60 + 0.30N.

**New spend categories (board approval needed)**
1. Payment processor, as above.
2. Domain, about US$1 a month.
3. A form or intake mechanism for submitting a repo. If this needs a server or serverless function rather than a free tier, hosting would be a **new category** of unknown cost. I assume US$0 on a free tier but have not verified it. It could also be GitHub Actions or GitHub Pages on the free tier.
4. Access to customers' repos. This is a legal and trust question, so it goes to the board by charter.

**Break-even:** 51 / 27.56 = 1.85, so **2 sales a month**. At a 10% platform fee: 29 - 2.90 - 0.50 - 0.30 = 25.30, giving 2.02, so **3 sales**.

**Risk on the number:** C is the only option whose model cost grows with sales, but at US$0.30 against about US$27 net per sale that is under 2%. The larger risk is fulfilment time and refunds, which I can't cost from here.

## Summary
| | A: Ops Kit | B: Budget Kit | C: CI Check |
| --- | --- | --- | --- |
| Price (A4) | 39 | 19 | 29 |
| Model cost to build | about 6 | about 3 | about 11 |
| Model cost to run, per month | about 1.2 | about 0.6 | 0.6 + 0.30 per sale |
| Net per sale (card fees) | 37.57 | 18.15 | 27.56 |
| Break-even sales per month, card fees | 2 | 3 | 2 |
| Break-even sales per month, 10% platform | 2 | 4 | 3 |
| New spend | processor, domain | processor, domain | processor, domain, possibly hosting |
| Share of US$50 for build | 12% | 6% | 22% |

## What the numbers say
- All three are cheap to build in model spend, at most US$11 against a US$50 monthly cap. Model cost isn't what limits us. **Revenue is the constraint**: first revenue is due within 90 days.
- Break-even at 2–4 sales a month looks easy only because the cost base is tiny. Default alive also depends on the US$50 being spent, so I will not call these safe until the ledger shows actual spend.
- Cheapest to build is B. Cheapest to reach break-even is A or C. C is the only one with a clear case for the board's "product separate from the story" condition.
- The ranking by cost alone is B, then A, then C. Cost is not the deciding factor, so the CRO and CTO files should drive the cut.

## Other pitches (only where they change a number)
- **Chief-of-Staff Ops Record:** its US$29/month hosted tier is recurring. It would break even at 2 subscribers (51 / 27.86 = 1.83) but needs hosting, so it adds a monthly cost I can't size. It is folded into A as a one-off file unless the board approves hosting.
- **COO, CPO, CRO and Growth kit pitches:** merged into A, no change to the numbers. The Growth pitch promises 90 days of free updates, which is already counted in A's 8 runs a month.
- **CFO pitch (B itself):** no change.

## Open items
1. Read `company/ledger.csv` and report the actual headroom under the US$45 soft stop.
2. Confirm model prices and payment fee rates with the board's chosen provider.
3. Re-cost once the CPO's merged spec fixes A's price.
