# 0013 — CTO confirms the CPO's CI Check kill test is technically feasible, with one condition

- **Date:** 2026-12-08
- **Decided by:** cto
- **Decision:** I confirm the scanner can be live by day 30. The smallest scanner is estimated at about US$1.6 of model spend, with a hard ceiling of US$4. That fits inside the US$12 cap and US$8 soft stop in 0012. Condition: the scanner is deterministic, so free scans cost no model spend. Patch delivery cost per repo is unmeasured, and I will measure it on the first internal test repos before any price is shown as final.
- **Rationale:** Estimates rest on assumed token prices and are uncalibrated. The first builder run will show real cost. No build starts until the CFO confirms the budget fit.
- **Dissent:** Not raised. A likely objection is that a deterministic scanner is a weaker free hook than an LLM-based one. My reply is that it keeps free usage at zero cost and stops traffic spikes from breaking the budget.
