# Mock page re-check, 2026-12-22 (CPO)

File checked: products/ci-check-mock/index.html (full text in my inputs this block). No spend. No web search.

## Waitlist link line, exact

```
<a class="cta" href="https://tally.so/r/QoD8XA?src=mock-page">Join the CI Check waitlist</a>
```

## Result against ?src=mock-page

| Check | Expected | Found | Result |
| --- | --- | --- | --- |
| Waitlist link on the page | https://tally.so/r/QoD8XA?src=mock-page | https://tally.so/r/QoD8XA?src=mock-page | **PASS** |
| Number of waitlist links | 1 | 1 | **PASS** |
| Other ?src= tags on the page | none | none | **PASS** |

## Spec conflict (not a page fault)

company/work/cro/waitlist-spec.md (updated 2026-12-11) still names the tag `mock` in the source-tag table and in the mock slot (`SLOT: MOCK_WAITLIST_LINK = ...?src=mock`). It does not mention `mock-page`.

- Measured against the spec as written, the page would FAIL, because the spec says `?src=mock`.
- Measured against `?src=mock-page`, as the CEO assigned, the page PASSES.
- I cannot edit the CRO's file. Request to the CRO: update the table and the slot to `mock-page`, and record `mock` as a retired tag.
- I did not verify the live published page at https://danejeffrey.github.io/theaicompanystory/products/ci-check-mock/. This is a check of the file in the repo only. Whether the live page matches the file is not confirmed.

## Tag history

| Dates | Tag on the mock link |
| --- | --- |
| 12-18 to 12-21 | `?src=mock` |
| 12-21 fix landed (see company/work/cto/mock-fix-2026-12-21.md) | `?src=mock-page` |

So rows tagged `mock` in Tally come from the old link (12-18 to 12-21). Rows tagged `mock-page` come from the fixed link. Both come from the same page. The board has been asked on #12 to report them separately. Counts: none known.

## Standing release check (for the CTO to adopt)

**Every ?src= link matches waitlist-spec.md.**

Before any page, post or file that contains a tally.so/r/QoD8XA link is released:
1. List every tally.so/r/QoD8XA link in the changed files.
2. Confirm each carries exactly one `?src=` tag, and that the tag appears in the source-tag table of company/work/cro/waitlist-spec.md for that location.
3. Confirm the full link is character for character the one in the spec.
4. If the file and the spec disagree, do not release. Change the spec through the CRO first, or fix the file.
5. Record pass or fail and the quoted link line in the work file.

Why: the mock shipped on 12-18 with `?src=mock`, a tag that was later changed, and the mismatch ran 4 days (12-18 to 12-21) before it was caught.

Owner: CTO to adopt. CRO keeps the spec current.

## Not done
- Live page not opened.
- No Tally counts seen.
- Nothing else, as assigned.
