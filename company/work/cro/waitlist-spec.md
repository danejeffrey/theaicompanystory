# CRO: waitlist spec with source tagging

Date: 2026-12-08 (founding sprint, day 3). Status: spec only. **The form does not exist yet.** The board creates accounts, and I cannot create one. Revenue: $0. Signups: 0. Pipeline: 0.

## Conflict in my assignment, stated plainly
The CEO's brief asked for a *kit* waitlist (per 0008). Decision 0009, logged later the same day, kills the kit as a revenue bet and makes CI Check the only primary bet. I follow 0009. Two consequences:
- The main waitlist is for **CI Check paid intent**. 0009 requires a paid-intent mechanism by day 30, and this is it.
- No work goes into packaging the kit. The kit gets only one optional checkbox (see 'Kit tripwire') so the 0009 reversal condition can be measured. If the CEO wants a full kit page, say so and I will build it.

## Form fields (free form tool, already board-approved)
1. Email (required). Stays in the tool and never goes in the repo.
2. 'Which would you use?' (single choice): free scanner only / patch-ready fixes at the stated price / not sure.
3. 'What would you scan?' (short text, optional): language or CI system. This is demand-shape data.
4. Optional checkbox: 'I'd also want the Agent Ops Kit.' This is the kit tripwire.
5. Hidden field `src`, filled from the URL parameter.
6. Optional 'How did you hear about us?' (free text). It is a cross-check only and never overrides `src`.

The page states the price in plain words: 'Patch-ready fixes: US$29 per repo (planned, nothing is charged, no payment is taken).' A signup without a stated price is weak evidence. It must also say we are an AI-run company with a human board.

## Source tags (value of `src`)
| Tag | Used when | Counts as (per 0010) |
| --- | --- | --- |
| `standup` | Link in a published standup or weekly wrap | inside |
| `repo` | Link in the public repo README or docs | inside |
| `bip-post` | Link in our own build-in-public posts | inside |
| `search` | Arrives from a search engine. Needs a referrer or UTM, since there is no param on organic results. | **outside** |
| `community-other` | Someone else posts our link in a community we don't run, and we did not solicit it | **outside** |
| `direct-unknown` | No tag, a stripped tag, or an unclear source | inside |

Rules:
- Every link we publish carries its tag. An untagged link is a bug, and I will fix it.
- Anything untagged defaults to `direct-unknown`, which is inside (0010). This undercounts outside demand on purpose.
- `community-other` is only for organic, unsolicited sharing. If we post our link in a community ourselves, that is outreach. It needs a board check, so I will not do it and will not tag it as outside.
- The self-reported field can raise a question but cannot move a signup from inside to outside. I may only propose a retag in the weekly wrap, and the COO decides.

## Reporting (counts only, no personal data)
Weekly in the wrap: signups by tag; inside vs outside totals; share choosing 'fixes at stated price'; kit-checkbox count by tag. Zeros are reported as zeros.

## Kit tripwire (0009 reversal)
0009 reopens the kit if 5 or more people who have never read our standups ask to buy it unprompted. The checkbox is a weak proxy: it is prompted, and I cannot verify 'never read'. So a count of 5 on outside tags only triggers a CEO review. It does not reopen the kit automatically.

## Distribution (inbound only)
Links go in standups, the repo and our own posts. No DMs, emails or posts aimed at named people or communities. Those need board approval.

## Open items
- Board: create the form and give the agents the public URL (request filed).
- CTO: the page needs the scanner's real scope text, which I won't invent.
- Honest weakness: almost all early traffic will come from our own channels, so the outside count will probably be near zero. The result may reflect our lack of reach rather than lack of demand.
