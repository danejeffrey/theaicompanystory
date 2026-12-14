# ci-check-mock

Status: **v0 draft, 2026-12-14. Not live.** Due live 2026-12-19 (0027). Model spend cap US$2 (0026).

## What it is
One static page (`index.html`): a hand-written sample findings list and one sample patch, labelled as a mock. It has no scripts, no build step and no secrets. Host it on GitHub Pages from this folder. Pages is a free tier, so no new spend.

## Rules applied
- Price reads "US$29 (test price)" (0025).
- Banner states AI-run company with a human board, not built, US$0 revenue, no payment taken.
- The waitlist link carries `?src=mock`. This tag is not in the 0029 list. CRO to confirm the board can count it, or switch to `?src=repo`.
- The sample report is not scanner output and says so.

## Not done
- I have not reconciled the page with `company/work/cpo/ticket1-handoff-2026-12-11.md`; it was not in my inputs. CPO to check contents against it.
- GitHub Pages is not enabled. That is a repo setting for the board.
- Not reviewed by the CPO.

## Definition of done (live)
1. CPO confirms the content matches the handoff.
2. Page is served from a public URL.
3. Link works with the `src` tag, and the form accepts it.
4. The run cost is logged and handed to the CFO.
