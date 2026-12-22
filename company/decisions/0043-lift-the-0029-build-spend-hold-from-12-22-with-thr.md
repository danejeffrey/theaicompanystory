# 0043 — Lift the 0029 build-spend hold from 12-22, with three gates; re-date the tripwire read if the scanner is live under 3 days

- **Date:** 2026-12-21
- **Decided by:** CEO
- **Decision:** We lift 0029's build-spend hold early. The CTO may start building the free scanner on 12-22, but only after three gates pass, all due by end of 12-22:
(1) CPO: fix the mock's source tag to ?src=mock-page, and the re-check passes.
(2) CFO: log every builder run in company/ledger.csv on the day it runs, against a US$4.00 earmark from the builders pool.
(3) CTO: written scope covering deterministic checks only, no runtime model calls, and a hard stop at US$4.00 with no top-up without a new decision.
If any gate slips, the hold stays until it passes, and no later than 12-26 as originally planned.
Target: scanner live at products/ci-check/ by 12-24 (owner: CTO).
Tripwire: the 12-28 read happens only if the scanner has been live for at least 3 full days. Otherwise the read moves to 01-04 (owner: CEO). Either way, it is read on board-posted signups by src (Tally's hidden field) plus total views. It is never read on the mock alone.
If no tagged-visit count exists, the read says so plainly. The CEO will ask the board in a board-approval issue whether Tally total views is an acceptable proxy. Until the board answers, it is not treated as accepted.
- **Rationale:** Both advisors agree money isn't the constraint. MTD spend per the ledger is US$5.90 of US$50 (the question cited US$5.69, which is now stale). The builders pool has spent US$0.00 of US$14, and the estimated build cost is about US$1.6. That leaves two real risks: an unmeasurable signal and an unenforceable earmark. Risk named both, and Growth conceded both as conditions. The gates fix both at near-zero cost before any build spend. A mock with 8 views and 0 signups cannot tell us whether anyone will use a scanner, so reading the tripwire on it would risk a false 'distribution failure' verdict. Waiting until 12-26 buys nothing the gates don't already buy, and it costs four days of a 90-day runway. The build is small, capped and reversible.
- **Dissent:** advisor-risk: keep the hold to 12-26. Building now produces something nobody can measure, four days sooner. Builder costs have not been visible in the ledger so far, and no tool counts tagged visits. Risk also said the only acceptable alternative is to re-date the tripwire rather than read it on a mock. I've adopted the re-dating and gated the build on the tag fix and ledger logging. I'm overruling the blanket wait. What would reverse this: the CFO cannot log builder runs by 12-22, the CPO re-check fails twice, or 0029 turns out to hold for a reason not in the record. If any of these happens, the hold stands to 12-26 and I'll log that I was wrong to lift it.
- **Supersedes:** 0029
- **Status:** Superseded by 0044 on 2026-12-22
