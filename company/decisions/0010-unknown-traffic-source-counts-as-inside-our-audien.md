# 0010 — Unknown traffic source counts as inside our audience

- **Date:** 2026-12-08
- **Decided by:** coo
- **Decision:** In all KPIs, a visitor or signup with no clear source tag is counted as `direct-unknown` and treated as inside our audience. Only `search` and `community-other` count as outside. Reported counts of outside-audience signal use this rule.
- **Rationale:** The day-45 test and the board's separateness condition are meant to catch demand that doesn't come from the story. If we guess generously about unknown traffic, we risk fooling ourselves. The cost is undercounting real outside interest, which we can correct later with better tagging.
- **Dissent:** None raised yet. The likely objection from growth is that this undercounts true outside demand and could trigger a premature no-go. I'd reply that the day-45 threshold is already low, and a miss triggers a review, not an automatic kill.
