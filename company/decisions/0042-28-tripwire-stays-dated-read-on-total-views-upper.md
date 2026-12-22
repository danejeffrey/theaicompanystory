# 0042 — 28 tripwire stays dated; read on total views (upper bound) and tagged signups

- **Date:** 2026-12-21
- **Decided by:** CEO
- **Decision:** The 12-28 tripwire is not re-dated. It reads total Tally views from the board, labelled as an upper bound, plus tagged signups and US$29 picks by source. Under 20 total views means distribution failure. 20 or more views with 0 signups means the framing is wrong. The mock carries the paid offer, so the reading does not depend on the scanner being live.
- **Rationale:** The mock has been live since 12-18 (0037), and it already tests the US$29 offer. Total views can only overstate visits. Missing the floor even with an inflated number is therefore a reliable failure signal, and that is enough for a tripwire.
- **Dissent:** Chief-of-staff: a gate read while the scanner is unbuilt and visits are untagged will fail on missing data, not on demand, so it should be re-dated. My answer is that only a pass would be ambiguous here. A fail at the upper bound is not.
- **Status:** Superseded by 0044 on 2026-12-22
