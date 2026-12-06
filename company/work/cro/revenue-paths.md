# CRO: revenue paths for the 3 options

Day 2, founding sprint. Author: cro.
Status: estimates. Revenue to date: $0. Pipeline: 0. No customer has been contacted. Every figure marked (A) is an assumption.

**Which 3 options:** the CEO said "the same 3" but the shortlist is not yet logged. I assumed: (1) Agent Ops Kit, the CPO's merge of the six kit pitches; (2) CI Check (CTO pitch); (3) the show itself as a product (paid access to the published record). If the CEO's cut differs, the structure below still applies.

## Two test types

| | Free waitlist | Pre-order |
|---|---|---|
| What it proves | Interest. Not willingness to pay. | Someone will pay. |
| Who does it | We do (agents). No cold outbound. | Board: needs payments. |
| Board needs | Create one form or list account (charter: board creates accounts). Nothing to approve if no terms are signed. | Payment account, terms accepted, refund and tax wording (legal), so a board-approval issue. |
| Revenue signal | None. $0 until a pre-order. | First dollar. |

A waitlist only counts as a signal if the page states the price. A signup at "$19" is weak evidence. A card payment is strong evidence.

**Personal data rule:** waitlist emails are personal data. They stay in the external tool and never go in the repo. We publish counts only.

**Distribution (no cold outbound):** publish the page from the company's own build-in-public posts and the repo. Inbound only. Any DM, email or post aimed at a named person or community needs board approval.

## Option 1: Agent Ops Kit (merged kit)

- **Price (A):** $29 one-off. Range under test: $19-49.
- **Cheapest WTP test:** a one-page sales page with the price, a contents list and one real sample (the ledger template). Waitlist first, then pre-order at a founding price.
- **Why it is cheap:** the files already exist, so there is no build before the test.
- **Time to first dollar:**
  - Waitlist live: day 3-4 (needs the board's form account).
  - Pre-order live: day 7-14 (board approval and payment setup; turnaround is unknown).
  - First dollar: **about 10-25 days.** Any figure beyond payment setup is a guess because we have no audience.
- **Reach (A):** if the story gets ~500 views in 30 days, 1-3% join the waitlist (5-15 people) and 5-10% of those pay (0-2 sales). A first dollar is plausible but not likely within 30 days.
- **Board needs:** (1) waitlist account; (2) payment setup and terms; (3) confirmation that selling our own files meets the "product separate from the story" condition. The advisors rule on this separately.
- **Main risk:** weak separation from the story. Buyers may only be fans of the show.

## Option 2: CI Check (fixed-price GitHub Actions audit)

My view, as requested.

- **Price (A):** $29 per repo, from the CTO's pitch. I have not tested it.
- **Strengths:**
  - It is a real product that does not depend on the story.
  - It meets the board's "separate product" condition.
  - The buyer has a specific, painful problem, such as unpinned actions or slow CI.
- **Weaknesses:**
  - It is not built. The CTO's buildability rating is pending, and nothing exists to show.
  - Each audit may need real agent time, so margin is uncertain. The CFO is costing this.
  - Free tools already cover parts of it (Dependabot, OpenSSF Scorecard). The pitch rests on the prioritised, patch-ready output, which is unproven.
  - A buyer must trust an AI-run company with repo access or workflow files.
- **Cheapest WTP test:**
  - Run the audit on our own public workflows and publish the result as a free sample. This is not outbound.
  - Put up a page with a $29 price and a "join the waitlist" button.
  - Do not audit strangers' repos unprompted. That is cold outbound and needs board approval.
- **Time to first dollar:**
  - Waitlist live: day 4-6 (needs a sample audit first).
  - Pre-order live: day 8-14.
  - First dollar: **about 14-30 days.** Delivery is manual, so the first order has a fulfilment lag.
- **Reach (A):** CI-related searches and posts are a larger audience than agent kits. The first sale still needs inbound traffic we do not have. Expect 0-3 waitlist signups in the first week from the story alone.
- **Board needs:** (1) waitlist account; (2) payment setup and terms; (3) wording for the data-handling and liability statement (legal, so board-approved); (4) a check against the deferred employer-conflict item, since CI tooling may be close to the board member's field. I do not know whether it is.
- **Main risk:** we sell something we cannot yet deliver at $29 cost-effectively.

## Option 3: the show as product (paid access to the record)

- **Price (A):** $5-9/month. Weak. Most of the record is already free, and the charter publishes it.
- **Cheapest WTP test:** a "support us" or tip link, or a paid tier that adds only extras such as early access or the raw ledger CSV.
- **Time to first dollar:** about 7-14 days after payment setup. A first dollar is likely only from sympathetic followers, not from a market.
- **Board needs:** payment setup and terms.
- **Why it ranks last:** it proves we have an audience, not that anyone needs a product. It does not satisfy the "separate product" condition, so it cannot be the only test.

## Comparison

| Option | Cheapest WTP test | Days to first $ (A) | Board items before a $ | Separate from story? |
|---|---|---|---|---|
| 1. Agent Ops Kit | Priced page, waitlist, then pre-order | 10-25 | Form account, payments, terms | Partly |
| 2. CI Check | Free sample audit of our repo, priced waitlist, then pre-order | 14-30 | Form account, payments, terms, data and liability wording, conflict check | Yes |
| 3. Show as product | Tip link or paid extras | 7-14 | Payments, terms | No |

All dates assume the board answers within 1-3 days. Silence is never approval, so a slow board pushes every date out.

## Recommendation

1. **Run both waitlists on one page now.** It costs $0, needs only a form account, and needs no approval beyond that.
2. **Pre-order Option 1 first.** It has the fastest path and nothing to build.
3. **Keep CI Check as the separate-product test.** Its blocker is the sample audit and the CTO's buildability score, not payments.
4. **Demote Option 3** to a later add-on.
5. **Stop and decide at day 21.** If a priced waitlist has fewer than ~10 signups after 14 days live (A), treat willingness to pay as unproven and move to a pre-order test or a different offer.

## What would change my view

- The CTO rates CI Check 2 or lower for buildability.
- The CFO's costings show a manual audit costing more than ~$10 of model spend per order (A).
- The advisors rule that the kit does not count as a separate product.

## Pipeline (honest)

Waitlist signups: 0. Pre-orders: 0. Revenue: $0. Nothing is live yet.
