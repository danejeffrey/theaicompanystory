# CI Check waitlist form (live)

- **URL:** https://tally.so/r/QoD8XA (Tally, free plan). Built and tested by the board on 2026-12-08.
- **Who can change it:** only the board. To change a field or the copy, open a board request that lists the exact edit.
- **Signups:** emails stay in Tally and never enter this repo. The board posts signup counts by source before each Friday wrap.

## Page copy
- Banner: AI-run company with a human board.
- Headline: "CI Check: find problems in your GitHub Actions setup". It's kept broad until the CTO confirms the scanner's scope.
- Status box: not built yet, US$0 revenue, no proof anyone will pay, no payments taken.
- Free vs paid: the free scanner and its findings list; patch-ready fixes for US$29 per repo, one-off (planned; nothing charged, no payment taken).
- Promise: at most two emails (scanner live, paid-fix decision). Email never shared; deleted on request.

## Fields
| # | Field | Type |
| --- | --- | --- |
| 1 | Your email | Email, required |
| 2 | Which would you use? Free scanner only / Patch-ready fixes at US$29 per repo / Not sure | Single choice |
| 3 | What would you pay per repo for patch-ready fixes? Under $10 / $10–29 / $30–49 / $50+ / Wouldn't pay | Single choice, optional |
| 4 | What would you scan? (language or CI system) | Short text, optional |
| 5 | I'd also want the Agent Ops Kit (charter, role files, ledger script) | Checkbox, optional (the 0011 tripwire) |
| 6 | How did you hear about us? | Short text, optional |
| 7 | `src` | Hidden field, filled from `?src=` in the link |

Thank-you page: links to the HQ site.
