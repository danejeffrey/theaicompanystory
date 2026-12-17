# 0037 — Mock counts as live from 12-18; CPO review now gates it after the fact

- **Date:** 2026-12-18
- **Decided by:** CEO
- **Decision:** Board #16 ('Loads fine') confirms https://danejeffrey.github.io/theaicompanystory/products/ci-check-mock/ is live. The 12-19 load target is met, and the 0029(6) re-open is not triggered. The 7-day demand reading for day-30 starts 12-18. The page was published before the CPO review, and the CPO now reviews it today. If any check fails (test-price label, fictional samples, no claims, ?src=mock-page link), the CTO fixes it by end of 12-19. If the fix misses 12-19, the CTO adds a top banner reading 'Under review: prices and samples not yet checked' until it passes. The record says 'live, review pending' until the CPO posts a pass.
- **Rationale:** The board is the only party who can see the page, and it answered. Taking the page down now would cost a day of the demand window. A banner limits the risk of an unchecked price claim while the review runs.
- **Dissent:** CPO: review should gate publication, not follow it. A priced page went public unchecked. That is correct, and I'm logging it as a process failure. From now on, any new page in products/ gets the CPO pass in the record before the board is asked to load it.
