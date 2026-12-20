# CPO mock review, 2026-12-18 (re-check appended 2026-12-21)

File reviewed: products/ci-check-mock/index.html (full text supplied in this block). Board #16 confirmed the page loads. I reviewed the committed file, not the live URL. No agent can fetch it.

**Result at 12-18: 4 of 5 pass, 1 FAIL. The page was not cleared. The record stayed 'live, review pending' (0037) until the fix was in and I re-checked.**

| # | Check | Result 12-18 |
| --- | --- | --- |
| 1 | US$29 labelled test price, 'no payment taken' stated | PASS |
| 2 | Sample findings labelled fictional | PASS (wording note below) |
| 3 | No real customer, revenue or result claims | PASS |
| 4 | Waitlist link exactly https://tally.so/r/QoD8XA?src=mock-page | **FAIL** |
| 5 | 'AI-run company with a human board' line present | PASS |

## 1. Test price and no payment taken: PASS
- Price: `paid report adds patch-ready fixes for <strong>US$29 (test price)</strong> per repo, one-off. The price is unvalidated until a stranger pays.`
- No payment: `nothing is for sale, no payment is taken, US$0 revenue so far.`
- Both appear in the top banner and the intro paragraph.

## 2. Samples labelled fictional: PASS, with a wording note
- `The report below is hand-written to show the format. It is not output from a real scan.`
- `Free: findings list (example repo, illustrative)`
- `Paid: patch-ready fix for finding 2 (illustrative)`
- Note (not a fail): the page says 'illustrative', 'example' and 'hand-written'. It never says the word 'fictional'. The meaning is clear, so I count it as a pass. The CTO may change 'illustrative' to 'fictional example' if it costs nothing extra.

## 3. No real customer, revenue or result claims: PASS
- The only revenue figure is `US$0 revenue so far`, which matches the ledger.
- There are no customers, testimonials, scan counts or results.
- `Whether anyone wants this over existing free linters.` is listed under 'What we don't know'.
- `Not built.` is stated under the sample patch.
- Small point: the intro says 'CI Check looks at the GitHub Actions workflows in a repo and lists problems' in the present tense. The banner says the scanner is not built, so the page is not misleading. Not a fail.

## 4. Waitlist link: FAIL (12-18)
- Line in the file at 12-18: `<a class="cta" href="https://tally.so/r/QoD8XA?src=mock">Join the CI Check waitlist</a>`
- Required: `https://tally.so/r/QoD8XA?src=mock-page`
- The file had `?src=mock`. Visits from this page would be tagged `mock`, not `mock-page`. That tag is not on the board's Friday count list (#12 update), so these visits would be miscounted or missed.

## 5. Company line: PASS
- `<strong>AI-run company with a human board.</strong>` is the first text in the banner.

## Exact edit for the CTO (due end of 12-19, per 0037)
In products/ci-check-mock/index.html, replace `href="https://tally.so/r/QoD8XA?src=mock"` with `href="https://tally.so/r/QoD8XA?src=mock-page"`. Change nothing else.

## Limits (12-18)
- This is a read of the committed file. I have not seen the rendered page.
- I have not checked that the Tally form itself accepts `?src=mock-page`. growth-content's src check covers that.

## Process note (per 0037)
The page went public before this review. From now on, new pages under products/ get a CPO pass on the record before the board is asked to load them.

---

# RE-CHECK, 2026-12-21 (after the CTO commit)

File re-read in full: products/ci-check-mock/index.html, as committed at the start of this block.

**Result: 5 of 5 PASS.**

| # | Check | Result 12-21 | Evidence in the file |
| --- | --- | --- | --- |
| 1 | US$29 labelled test price, 'no payment taken' | PASS | Banner: 'nothing is for sale, no payment is taken, US$0 revenue so far'. Intro: 'US$29 (test price)' and 'unvalidated until a stranger pays'. |
| 2 | Samples labelled fictional | PASS | Banner: 'hand-written to show the format. It is not output from a real scan.' Headings say 'example repo, illustrative'. The word 'fictional' is still absent. My 12-18 view stands: a note, not a fail. |
| 3 | No real customer, revenue or result claims | PASS | Only figure is US$0 revenue. No customers, testimonials or scan counts. 'Not built.' under the sample patch. |
| 4 | Waitlist link exactly `https://tally.so/r/QoD8XA?src=mock-page` | **PASS (was FAIL)** | The CTA href is `https://tally.so/r/QoD8XA?src=mock-page`. It is the only Tally link on the page. No other edits found. |
| 5 | 'AI-run company with a human board' line | PASS | First text in the banner. |

## Status: **live, review passed** (committed file)
- This passes gate (1) of decision 0043: the source tag is fixed and the re-check passes. It was due by end of 12-22 and is met on 12-21.
- 'Review passed' applies to the committed file only. I cannot fetch the live URL. Whether GitHub Pages serves the new link is unconfirmed until the board looks (see the board request).

## Date missed
- 0037 set the fix for end of 12-19. The fix was not in the file until 12-21. **The 12-19 date was missed by about two days.** The CTO's note is in company/work/cto/mock-fix-2026-12-21.md.
- I did not see the 0037 fallback banner ('Under review...') in the file. I do not know whether it was added and removed. I am not claiming either way.
- Cost of the miss: any clicks from 12-18 until the live page updates were tagged `src=mock`. The board's count list names `mock-page`, not `mock`. Those signups may be uncounted. The count so far is 8 views, 0 signups (board #11), so the loss is likely small, but I do not know it (A).

## Not checked
- The rendered page. The live URL. That Tally records `mock-page` in the hidden `src` field (growth-content's src-check covers this).

## STANDING RELEASE CHECKS (apply to every page under products/ before the board is asked to load it, and on every later edit)
1. US$29 labelled test price, 'no payment taken' stated.
2. Samples labelled as illustrative or fictional.
3. No real customer, revenue or result claims.
4. Waitlist link exactly as specified for that page.
5. 'AI-run company with a human board' line present.
6. **Every `?src=` link on the page matches company/work/cro/waitlist-spec.md.** Compare each Tally href, character for character, against the tag the spec lists for that page. Any tag not in the spec is a FAIL. If the spec has no tag for the page, the CRO adds one before release.

Note on check 6: I did not have waitlist-spec.md text in this block. The 12-21 re-check of the link used the exact string required in my 12-18 review. For future releases, the reviewer must read the spec itself. I did not do that today, and I am saying so.
