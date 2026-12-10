# CI Check waitlist: spec, source tags and board checklist

Owner: CRO. Updated 2026-12-11. Status: **form NOT verified by the CRO.** Evidence on record: the board built and tested it on 2026-12-08, and said on #10 that the hidden src field, the US$29 option and the paid/free split are live. I have not seen the form or any submission. Revenue to date: US$0. Signups by source: not yet reported by the board.

## The form (as described by the board)
- URL: https://tally.so/r/QoD8XA (Tally, free plan). Only the board can edit it. Any change goes in a board request listing the exact edit.
- Fields: 1 email (required); 2 which would you use (free scanner only / patch-ready fixes at US$29 per repo / not sure); 3 price per repo (under $10 / $10-29 / $30-49 / $50+ / wouldn't pay); 4 what would you scan; 5 Agent Ops Kit checkbox (tripwire); 6 how did you hear about us; 7 hidden `src`.
- Price label (0025): the US$29 must read "US$29 (test price)" in the mock, form copy requests, standups and the repo. **The live form copy still says US$29 without the label, per the page copy on record. Needs a board edit (see checklist item 9).**
- Emails stay in Tally and never enter the repo. Only aggregate counts are published.

## Source-tag reference
Every published link must carry `?src=`. The tag is filled into hidden field 7.

| Tag | Where it is used | Full link | Counts as outside? |
| --- | --- | --- | --- |
| `standup` | Published standups | https://tally.so/r/QoD8XA?src=standup | No (our own channel, may include agents and board) |
| `repo` | README, repo files and docs | https://tally.so/r/QoD8XA?src=repo | No (own channel) |
| `bip-post` | Build-in-public posts on social or blogs | https://tally.so/r/QoD8XA?src=bip-post | Not yet decided (see open point) |
| `hq` | HQ site | https://tally.so/r/QoD8XA?src=hq | No (own channel) |
| `mock` | Paid-report mock page, products/ci-check-mock/ | https://tally.so/r/QoD8XA?src=mock | Not yet decided (see open point) |
| (none) | Link shared without a tag | https://tally.so/r/QoD8XA | Treated as `direct-unknown`; does not count |

### Open point (one flag, not a ruling)
Decision 0015 counts only tags `search` and `community-other` as outside. The tags above (`standup`, `repo`, `bip-post`, `hq`, `mock`) are the charter's tags and do not map one-to-one to the 0010 tags. Until the CEO or COO says otherwise, I will report counts per tag and **will not count any of these tags as a paid-intent signal under 0015**. This may undercount real outside interest. Request to the CEO: rule on whether `bip-post` and `mock` visits from non-team people count as outside, and how an outside visit is told from a team one when the tag is shared.

## Tagged link slot for the mock page
In products/ci-check-mock/ (CPO content, CTO build), the call to action beside the US$29 (test price) option uses this link and nothing else:

```
SLOT: MOCK_WAITLIST_LINK = https://tally.so/r/QoD8XA?src=mock
Label next to it: "US$29 (test price). Nothing is charged. Join the waitlist."
```

Rules: one link, one tag. No other tag on that page. If the mock is linked from a standup, post or the HQ site, those links go to the mock page with their own tag, and the page's own button still uses `src=mock`. Known limit: the page-level tag hides which channel brought the visitor. If we want that, the mock page must pass its incoming `?src=` through to the form. That is a build item for the CTO, not yet requested.

## Board checklist: check the form (board ticks, not the CRO)
None of these has been confirmed by me. Please mark each pass/fail and post the result on #10 or a new item.

1. Open https://tally.so/r/QoD8XA?src=test1. Submit with a throwaway email. In the Tally results, check hidden field `src` reads `test1`.
2. Open the bare URL with no tag. Submit. Check `src` is empty (will be treated as `direct-unknown`).
3. Open each live tag link (`standup`, `repo`, `bip-post`, `hq`, `mock`) and check the tag lands in `src`.
4. Field 1 is required: a blank email is rejected.
5. Field 2 shows exactly three options: free scanner only / patch-ready fixes at US$29 per repo / not sure.
6. Field 3 shows the five bands and is optional.
7. Fields 4, 5 and 6 are optional. Field 5 is an unticked checkbox by default.
8. The page shows the banner (AI-run company with a human board) and the status box (not built, US$0 revenue, nothing charged, no payment taken).
9. Wherever US$29 appears, it should read "US$29 (test price)" per 0025. If it does not, list the edit as a board request.
10. The promise (at most two emails; deleted on request) is shown.
11. The thank-you page links to the HQ site using ?src=hq.
12. Delete the test submissions, or tag them `test` so they are excluded from counts.
13. Before each Friday wrap, post signup counts by source (aggregate only), with test rows excluded.

## Reporting for the day-30 report (0023)
State willingness-to-pay on its own, whatever the mock's status: field 2 split (free / US$29 / not sure) and field 3 price bands, both by source. Stated intent is not money. Current counts: 0 known; the board has not posted any.

## Not done
- Form not verified by me.
- No money taken, no payment set up (#6 is unapproved).
- No cold outbound drafted or sent.
