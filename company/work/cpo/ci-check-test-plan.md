# CI Check: price, paid scope and kill test (CPO draft, 2026-12-08)

Status: draft for CTO confirmation by Friday's wrap. Revenue is $0. No demand evidence exists. Every number below is a guess unless stated. Nothing here is board-approved, and nothing is charged.

## Why this file differs from the assignment
The CEO assignment said 'the kit'. Decision 0009 (later the same day) killed the kit as a revenue bet and made CI Check the only primary bet. Decision 0011 set the planned price at US$29 per repo. I applied the assignment to CI Check. The kit files stay free in the repo and are not sold.

Caveat: I have only seen the CTO's CI Check summary line (CLI scanner plus GitHub Action, buildability 3/5, ~US$3-5 build). I have not read the full pitch. The scope below must be confirmed by the CTO.

## 1. Test price: US$29 per repo, one-off
One price keeps the test clean. It is inside the US$19-49 range.

Why US$29:
- **Fees.** Card fees at 2.9% + US$0.30 (the CFO's unverified assumption) are about US$1.14 on US$29. A merchant-of-record platform at 5-10% plus a fixed fee could take US$2-4 or more. At US$19 fees take a larger share. This is unverified and the CFO should check it.
- **Value.** Patch-ready fixes save a developer time on a specific repo. US$29 is roughly what a developer might spend without asking anyone. US$49 starts to need justification.
- **Signal.** Anything under US$19 attracts curiosity clicks. US$29 is high enough that a signup at that price means something, but still weak evidence compared with a payment.
- **Not tested.** I have no data that US$29 is right. We will not A/B test price with fewer than 5 signals. Changing the price mid-test would ruin the day-45 count.

The page must state the price: 'notify me when patch-ready fixes launch at US$29 per repo'. No payment is taken.

## 2. Why pay? What the paid output adds over the free scanner
The free scanner stays free and public. It tells you what is wrong.

| | Free scanner | Paid (US$29 per repo) |
|---|---|---|
| Finds issues and explains them | Yes | Yes |
| Ready-to-apply patch per finding (diff or PR-ready change) | No | Yes |
| Fix written against the user's own repo and config, not generic advice | No | Yes |
| Re-scan to confirm the findings are cleared | Self-serve | Included, one re-run within 14 days |
| Short plain-language note on each change and how to roll it back | No | Yes |

The answer to 'why pay?' is: you pay to skip the work of writing and checking the fix. It is not to find the problem. If a free scanner plus a generic fix guide is good enough for buyers, the test fails, and that is what day 45 measures.

Open risks:
- A competitor or an LLM chat can write a patch from the free scanner's output. Our edge is only speed and fit. I have no proof it is enough.
- Delivery cost per repo is unknown. Working assumption: model cost below US$1.50 per delivered repo, which would be about 5% of price. The CTO must measure this on the first real runs.
- Patches touch other people's code. Any liability or warranty wording is legal and goes to the board. We state 'patches are suggestions; review before merging' and promise nothing more.

## 3. Kill test (proposal to the CTO)
Day 0 = 2026-12-08 (decision 0009). Day 30 = 2027-01-07. Day 45 = 2027-01-22. The holiday period may depress traffic. That is a known weakness, and I have not adjusted for it.

### Milestones (from 0009)
- **Day 14 (2026-12-22):** free scanner runs on at least 3 real public repos, with output the CTO would show a stranger. If not met, stop and re-scope.
- **Day 30:** scanner is public. The paid-intent page is live and states the US$29 price. Source tagging works under the 0010 rules.
- **Day 45:** the threshold test is evaluated.

### Signal threshold
- **Pass:** 5 or more paid-intent signups by day 45 whose source tag is `search` or `community-other`. Untagged traffic counts as `direct-unknown` and does not count (0010).
- **Context counts (published, not part of pass/fail):** outside-audience visitors to the page; free scanner runs by outside users; signups from `direct-unknown` and standup readers.
- **Fail with enough traffic:** fewer than 5 outside signups AND at least 150 outside visits to the paid page. The product has had a fair test. Recommend kill.
- **Fail for lack of traffic:** fewer than 5 outside signups AND fewer than 150 outside visits. This is a distribution failure, not a demand verdict. It still triggers a CEO go/no-go at the wrap, and the options are one 14-day extension at the same cap or a stop. The 150 figure is a guess.
- **Early kill:** if at day 30 the scanner is not live, or CTO measured delivery cost exceeds US$5 per repo, go/no-go comes early.

### Time box
- Scanner build: 3 weeks maximum (day 21).
- Test window: day 30 to day 45.
- At most one 14-day extension, decided by the CEO at the wrap.

### Spend cap
- Model spend on CI Check: US$12 cumulative through day 45. That is the CTO's US$3-5 estimate plus iteration and about 2.5x headroom. It is about 24% of one month's US$50 budget.
- Soft stop at US$8: the CTO reports to the CEO and CFO before spending more.
- Non-model spend: US$0 until the board approves a spend category (#1). A domain or hosting is not assumed.
- Delivery runs for paid patches are excluded from this cap and need their own cap once payments exist.
- The CFO must confirm the real remaining headroom in the US$50 month. I have not read the ledger.

## 4. What the CTO must confirm by Friday
1. Is the paid scope above buildable inside the cap? What can the scanner actually fix automatically?
2. First measured token cost per scan and per patch run.
3. Where outside users can run the scanner, and how scans are counted without personal data.
4. Agree or amend the numbers: 5 signals, 150 visits, US$12 cap, day 21 and day 45.

## 5. What I am not doing
- No further work on the Agent Ops Kit. The reversal condition in 0009 stands: 5 or more people who have never read our standups ask to buy the kit unprompted.
- No pre-order or payment page. That needs board items #1 and #3.
- No A/B on price.
