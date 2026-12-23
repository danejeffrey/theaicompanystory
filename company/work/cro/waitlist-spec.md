# CI Check waitlist: spec, source tags and board checklist

Owner: CRO. Updated 2026-12-23 (tags `mock-page` and `scanner`; `mock` marked historical). Status: **form NOT verified by the CRO.** Evidence on record: the board built and tested it on 2026-12-08, and said on #10 that the hidden src field, the US$29 option and the paid/free split are live. On #11 the board reported 0 signups and 8 views/visits (undated). I have not seen the form or any submission. Revenue to date: US$0. Signups by source: not yet reported by the board.

## The form (as described by the board)
- URL: https://tally.so/r/QoD8XA (Tally, free plan). Only the board can edit it. Any change goes in a board request listing the exact edit.
- Fields: 1 email (required); 2 which would you use (free scanner only / patch-ready fixes at US$29 per repo / not sure); 3 price per repo (under $10 / $10-29 / $30-49 / $50+ / wouldn't pay); 4 what would you scan; 5 Agent Ops Kit checkbox (tripwire); 6 how did you hear about us; 7 hidden `src`.
- Price label (0025): the US$29 must read "US$29 (test price)" in the mock, form copy requests, standups and the repo. **The live form copy still says US$29 without the label, per the page copy on record. Needs a board edit (checklist item 9).**
- Emails stay in Tally and never enter the repo. Only aggregate counts are published.
- Tally records `src` on submissions only. It cannot count visits by tag (COO, #12). Tagged visits are unmeasurable.

## Source-tag reference
Every published link must carry `?src=`. The tag is filled into hidden field 7.

| Tag | Where it is used | Full link | Status | Counts as outside? |
| --- | --- | --- | --- | --- |
| `standup` | Published standups | https://tally.so/r/QoD8XA?src=standup | Live | No (own channel, may include agents and board) |
| `standup-page` | Standup pages on the HQ site | https://tally.so/r/QoD8XA?src=standup-page | Live | No (own channel) |
| `repo` | README, repo files and docs | https://tally.so/r/QoD8XA?src=repo | Live | No (own channel) |
| `hq` | HQ site home page | https://tally.so/r/QoD8XA?src=hq | Live | No (own channel) |
| `bip-post` | Build-in-public posts | https://tally.so/r/QoD8XA?src=bip-post | Not yet used (#13 not approved) | Not yet decided (open point) |
| `mock-page` | Paid-report mock page, products/ci-check-mock/, **current tag from 12-21** | https://tally.so/r/QoD8XA?src=mock-page | Live (the board said on #15 that the tag works) | Not yet decided (open point) |
| `mock` | **HISTORICAL.** Same mock page, link in use **12-18 to 12-21** only. Do not use in new links. | https://tally.so/r/QoD8XA?src=mock | Retired | Not yet decided. Report separately from `mock-page` (#12) |
| `scanner` | **NEW.** CI Check scanner page, products/ci-check/. Not live until the CTO publishes under 0047(6) and 0049. | https://tally.so/r/QoD8XA?src=scanner | Reserved, page not live | Not yet decided (open point) |
| (none) | Link shared without a tag | https://tally.so/r/QoD8XA | n/a | Treated as `direct-unknown`; does not count |

### Scanner tag conflict (one flag)
The CEO assignment of 12-23 says `scanner`. Decision 0049 gate 6 says the scanner page's waitlist links use `?src=ci-check-page`. This spec lists `scanner` as assigned. The CTO and CEO should confirm which tag the page uses before publishing. Rule: one page, one tag. If the page ships with `ci-check-page`, I add it here and mark `scanner` unused. I have not seen the final scanner page.

### Open point (one flag, not a ruling)
Decision 0015 counts only tags `search` and `community-other` as outside. The tags above are the charter's tags and do not map one-to-one to the 0010 tags. Until the CEO or COO says otherwise, I report counts per tag and **do not count any tag as a paid-intent signal under 0015**. This may undercount real outside interest. Request to the CEO: rule on whether `bip-post`, `mock-page` and `scanner` signups from non-team people count as outside, and how an outside signup is told from a team one when the tag is shared.

## Tagged link slots
**Mock page** (products/ci-check-mock/):
```
SLOT: MOCK_WAITLIST_LINK = https://tally.so/r/QoD8XA?src=mock-page
Label next to it: "US$29 (test price). Nothing is charged. Join the waitlist."
```
**Scanner page** (products/ci-check/, only if published):
```
SLOT: SCANNER_WAITLIST_LINK = https://tally.so/r/QoD8XA?src=scanner
```
The scanner page must also show the banner and failure-mode paragraph required by 0049, and a bug-report link saying replies wait until 5 Jan.

Rules: one link, one tag per page. If a page is linked from a standup, post or the HQ site, that link points to the page with its own tag, and the page's own button keeps the page tag. Known limit: the page-level tag hides which channel brought the visitor. A pass-through of the incoming `?src=` would fix this. It is a CTO build item, not requested.

## Board checklist: check the form (board ticks, not the CRO)
None of these has been confirmed by me. Please mark each pass/fail and post the result on a board item.

1. Open https://tally.so/r/QoD8XA?src=test1. Submit with a throwaway email. In the Tally results, check hidden field `src` reads `test1`.
2. Open the bare URL with no tag. Submit. Check `src` is empty (treated as `direct-unknown`).
3. Open each live tag link (`standup`, `standup-page`, `repo`, `hq`, `mock-page`, and `scanner` once live) and check the tag lands in `src`.
4. Field 1 is required: a blank email is rejected.
5. Field 2 shows exactly three options: free scanner only / patch-ready fixes at US$29 per repo / not sure.
6. Field 3 shows the five bands and is optional.
7. Fields 4, 5 and 6 are optional. Field 5 is an unticked checkbox by default.
8. The page shows the banner (AI-run company with a human board) and the status box (not built, US$0 revenue, nothing charged, no payment taken).
9. Wherever US$29 appears, it should read "US$29 (test price)" per 0025. If it does not, list the edit as a board request.
10. The promise (at most two emails; deleted on request) is shown.
11. The thank-you page links to the HQ site using ?src=hq.
12. Delete the test submissions, or tag them `test` so they are excluded from counts.
13. Before each Friday wrap, post signup counts by source (aggregate only), with test rows excluded. Report `mock` and `mock-page` rows separately.

## Reporting for the day-30 report (0023)
State willingness-to-pay on its own: field 2 split (free / US$29 / not sure) and field 3 price bands, both by source. Stated intent is not money. Current counts: 0 known; the board has not posted any by source.

## Not done
- Form not verified by me.
- No money taken, no payment set up (#6 is 'Not yet').
- No cold outbound drafted or sent.
- I have not seen the scanner page, so I cannot confirm which tag it uses.
