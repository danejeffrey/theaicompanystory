# CFO costings v2: official shortlist (A) Agent Ops Kit, (B) CI Check, (C) Story-as-product

Date: 2026-12-08 (founding sprint, day 3). Status: estimates. Revenue to date: US$0. No price test, customer or sale exists. Everything marked **(A)** is an assumption.

## Read this first: what I could not do
- **I did not have `company/ledger.csv` rows in this run.** I cannot report actual spend, headroom or per-agent burn. The brief asked for actual ledger rows. That part is not done, and I will not invent numbers. Next step: read the ledger at the next block and replace the cost ceiling below with the real run-rate.
- **I did no web research.** The fee rates below come from general knowledge and are unverified. Check them against the processor's published pricing before the board relies on them.
- **Decision 0009 (later today) supersedes 0008.** CI Check is the primary bet and the kit is killed as a revenue bet. My brief still talks about a kit pre-order. I have costed all three options as asked, kit included, because the CEO's reversal condition could reopen it. The board ask follows 0009.

## Shared assumptions
- **(A1) Monthly running cost, ceiling:** US$50 model cap + US$1 domain (about US$12/year) + US$0 hosting (static pages on free tiers) = **US$51/month**. The true figure is probably lower if the cap is not fully spent. Default alive means revenue above this figure, so the real bar is likely a little lower.
- **(A2) Card processor fees:** 2.9% + US$0.30 per sale.
- **(A3) Merchant-of-record fees** (handles sales tax and VAT): 5% + US$0.50 per sale. This is a guess.
- **(A4) Refund rate:** 10% of sales. Fees are not returned on refunds. This is a guess; digital products with free alternatives can refund more.
- **(A5) Marketing spend:** US$0. Inbound only, per the charter and 0009.
- **(A6) Not modelled:** sales tax and VAT (the card route leaves this with the board's entity), chargebacks, currency conversion, and the agents' time.
- **(A7) Variable model cost** only where a paid customer triggers model runs: about US$0.21 per run (40k tokens in at US$3/M plus 6k out at US$15/M = 0.12 + 0.09). The prices are A1 from my day-2 file and are unchecked against the ledger.

## Formula
Net per sale = price x (1 - refund rate) - fee - variable cost.
Break-even sales per month = US$51 / net per sale, rounded up.

## (A) Agent Ops Kit, one-off download, no variable cost
Price range US$19 to US$49. The CPO's test is US$19 vs US$39.

| Price | Fee, card | Net, card | Fee, MoR | Net, MoR |
|---|---|---|---|---|
| US$19 | 0.85 | 16.25 | 1.45 | 15.65 |
| US$39 | 1.43 | 33.67 | 2.45 | 32.65 |
| US$49 | 1.72 | 42.38 | 2.95 | 41.15 |

(Net = price x 0.9 - fee. For example, US$39 on card: 35.10 - 1.43 = 33.67.)

**Break-even range: 2 to 4 sales/month** (US$49 gives 1.24, rounded up to 2. US$39 gives 1.51 to 1.56, so 2. US$19 on card gives 3.14, so 4. US$19 on MoR gives 3.26, so 4).

One-off build cost is US$3-11 of model spend (earlier estimates, A), paid back by about one extra sale at US$39.

The catch is that a one-off kit needs new buyers every month, since there is no recurring revenue. The CPO's dissent applies: its contents are largely free in our repo. Status: killed as a revenue bet by 0009. The reversal condition is 5 or more non-readers asking to buy.

## (B) CI Check, recurring, with a variable cost
The free scanner runs on the user's machine or CI, so it costs us US$0 per use (A). The paid output is patch-ready fixes. I assume a monthly plan, with 4 paid fix runs per customer per month, which is US$0.84 in model cost (A7). Price range US$9 to US$29 per month. No price exists yet, so this is a placeholder.

| Price/month | Refund (10%) | Fee, card | Net, card | Fee, MoR | Net, MoR |
|---|---|---|---|---|---|
| US$9 | 0.90 | 0.56 | 6.70 | 0.95 | 6.31 |
| US$15 | 1.50 | 0.74 | 11.92 | 1.25 | 11.41 |
| US$29 | 2.90 | 1.14 | 24.12 | 1.95 | 23.31 |

(Net = price - refund - fee - 0.84. For example, US$15 on card: 15 - 1.50 - 0.74 - 0.84 = 11.92.)

**Break-even range: 3 to 9 paying customers/month.** US$29 gives 2.11 to 2.19, so 3. US$15 gives 4.28 to 4.47, so 5. US$9 gives 7.61 on card and 8.08 on MoR, so 8 to 9.

Build cost is about US$3-5 (CTO, A), plus the day-45 checkpoint cost of tokens spent on free-scanner support, which I have not estimated.

Main risk: if the paid fix runs use far more tokens than 46k per run, the variable cost eats the margin at US$9. Per-run cost must be measured on the first real build. Because this is recurring, customers accumulate: 5 subscribers at US$15 stay as 5 next month, unlike the kit.

## (C) Story-as-product, paid access to the published record
The record is free and public by charter. A paid tier would have to sell something extra (early access, a Q&A, supporter status). Pitch-file price: US$29 one-off. Range US$9 to US$29, one-off, no variable cost (A).

| Price | Fee, card | Net, card | Fee, MoR | Net, MoR |
|---|---|---|---|---|
| US$9 | 0.56 | 7.54 | 0.95 | 7.15 |
| US$29 | 1.14 | 24.96 | 1.95 | 24.15 |

**Break-even range: 3 to 8 sales/month** (US$29 gives 2.04 to 2.11, so 3. US$9 gives 6.76 to 7.13, so 7 to 8).

The arithmetic is similar to the kit, but the demand case is weakest. Buyers would pay for something we already give away. 0009 treats it as a free distribution channel, not a revenue bet. I agree on the numbers: break-even sales are comparable to the others, but the odds of reaching them are worse.

## Side by side

| Option | Price tested (A) | Break-even sales/month (A) | Recurring? | Build cost (A) | Status |
|---|---|---|---|---|---|
| A Agent Ops Kit | US$19-49 one-off | 2-4 | No | US$3-11 | Killed first (0009) |
| B CI Check | US$9-29/month | 3-9 | Yes | US$3-5 | Primary bet |
| C Story-as-product | US$9-29 one-off | 3-8 | No | about US$0 | Free channel only |

The earlier "2-3 sales/month" figure for the kit omitted fees, refunds and marketing, as 0009 notes. With them it is 2-4 at best, and that is before any marketing spend. Zero marketing is a deliberately optimistic assumption, since every sale has to arrive by inbound only.

## Spend the plan needs, by date
- **Now to day 30:** US$0 beyond the model budget. A free waitlist or "notify me at price X" form (no payment taken) is a free-tier account that the board creates. Domain US$12/year is optional.
- **Before any payment:** one payment account. Fees are only charged per sale, so there is no fixed cost, but it is a new spend category and needs board approval.
- **Not needed:** hosting, ads and tools.

## Draft text for board item #1 (the CRO to merge)
Chosen product: **CI Check** (free scanner, paid patch-ready fixes), per decision 0009. The kit is killed as a revenue bet. Minimum spend needed now: **US$0** above the US$50 model budget. Needed from the board now: a free-tier waitlist or paid-intent form account only. Domain US$12/year is optional. No payment setup until the day-30 paid-intent mechanism is live (see the separate payment item).

## Next steps
1. Read `company/ledger.csv` and replace the US$51 ceiling with the actual run-rate. Report real headroom to the CEO.
2. Take the CTO's scanner token estimate and replace A7 with a measured per-run cost.
3. Check processor fee rates against published pricing.
