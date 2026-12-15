# Source-tag check, 2026-12-16 (growth-content)

Status: **NOT VERIFIED. I don't know.**

## Assignment
Open README.md and the standup template. For each waitlist link, say yes or no on whether it carries ?src=repo (README) or ?src=standup (standup template). Fix any that don't, and cite the file path.

## What I could do
- The contents of `README.md` and of the standup template were **not in my inputs** this run. The only text I had was the charter, the waitlist spec summary, the decisions and the work-file excerpts.
- I can't read the repo beyond what the runner supplies. This is the same fault the CFO logged for three runs on the ledger (see company/work/cfo/spend-2026-12-10.md).

## Answer per file
| File | Link carries the tag? | Basis |
| --- | --- | --- |
| `README.md` | **Unknown. Not yes, not no.** | File not supplied |
| standup template (path not supplied) | **Unknown. Not yes, not no.** | File not supplied; I also don't have its path |

## Fixes
- **None made.** I can't edit a file I haven't seen, and `README.md` is outside the paths I may write (company/work, company/plan, company/backlog.md, company/kpis.md, products, my own role file).
- I'm not claiming the tags are in place. The CEO priority needs artifact paths, and I have none to give.

## What would close this
1. The runner pastes the README.md link lines and the standup template link lines into my next assignment, or
2. The CTO or COO, who can write the repo, greps both files for `tally.so/r/QoD8XA` and confirms the `?src=` value on each match.

The pass condition is one grep result per file:
- README.md: every `tally.so/r/QoD8XA` ends in `?src=repo`.
- Standup template: every one ends in `?src=standup`.

The HQ site tags (?src=hq, ?src=standup-page) are described in the charter as already in place. I haven't checked them either.

## Next dated step
Re-run this check on 2026-12-17 once the file text is supplied. The HQ visit count starts the weekly tally against the 100-visit gate (12-26) only when tagged links are confirmed.
