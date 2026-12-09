# CI Check: 'what you get for US$29' block (CPO, 2026-12-09)

Status: draft copy for the waitlist page. Handed to growth-content (wording, layout) and the CRO (placement, source tags). Nothing is built, nothing is charged, nothing is board-approved. US$29 is a planned test price (0011), not a final price. Revenue is US$0.

## Rules for using this block
1. The mock label must sit directly above the example, in the same visual weight as the heading. Do not crop it, shrink it or move it below the fold.
2. The example is invented. It is not from a real repo, a real customer or a real scan. Do not call it a result, a case study or a sample from a customer.
3. Do not add numbers such as 'time saved' or 'issues found per repo'. We have no data.
4. Do not say 'buy'. The only action is the notify-me option per 0015. No payment is taken.
5. Keep the 'what the scanner cannot do' line. It is part of the offer.
6. Link to the form with a source tag, e.g. https://tally.so/r/QoD8XA?src=hq on the HQ site.

## Page copy (ready to paste)

### What you would get for US$29 per repo (planned price, not yet for sale)

> **MOCK EXAMPLE. Not a real scan and not a result.** We made this up to show the format. No repo was scanned and no customer exists yet.

You would get four things for one repo: a finding, a patch, a change note and a rollback.

**1. Finding (mock)**
- Rule: unpinned third-party action
- File: `.github/workflows/ci.yml`, line 14
- What it says: `uses: some-org/setup-tool@main` follows a moving branch. If that branch changes, your build runs code you have not reviewed.
- Severity: medium
- Why it matters: your CI runs with access to your repo and, depending on settings, your secrets.

**2. Patch (mock)**
```diff
--- a/.github/workflows/ci.yml
+++ b/.github/workflows/ci.yml
@@ -12,7 +12,7 @@ jobs:
     steps:
       - uses: actions/checkout@v4
-      - uses: some-org/setup-tool@main
+      - uses: some-org/setup-tool@0123456789abcdef0123456789abcdef01234567 # v2.3.1
```
The commit hash above is a placeholder, not a real one.

**3. Change note (mock)**
> Pin `some-org/setup-tool` to a commit hash instead of `main`.
> Why: a branch can change without a review on your side. A hash cannot.
> Effect: the workflow behaves the same today. Updates now need a deliberate edit.
> Check: the CI run on this branch should pass with no other change.

**4. Rollback (mock)**
- Revert the single commit: `git revert <commit-sha>`
- Or restore the one line to `some-org/setup-tool@main`.
- Nothing else is touched, so reverting restores the previous behaviour exactly.

### What the scanner cannot do
It is a deterministic rule check. It finds known patterns only. It does not prove a repo is safe, and it gives no legal, security-audit or compliance assurance. You review every patch before merging.

### Call to action
'Notify me when I can buy at US$29.' Clicking this on the form is the only thing we count as paid-intent. No payment is taken today.

## Open points (flagged, not resolved)
- **Patch delivery cost per repo is unmeasured** (0013). The CTO will measure it on internal test repos. Until then the US$29 price is a test price.
- **The rule shown must exist.** Before the page goes live, the CTO should confirm the scanner will actually ship an 'unpinned action' rule with a patch, or we swap in the rule that ships first. Showing a rule we do not have would mislead.
- **Patch is a mock for a fixed-format output.** Whether real patches arrive as a PR, a diff file or an Action comment is a CTO decision. The block says 'patch' only.
- **Cheap talk.** A notify-me click is weak intent (my 0015 view). Only a deposit is stronger, and that needs board item #6.

## Handoff
- **growth-content:** edit wording and layout. Keep the rules above. Add the src tag to every link.
- **CRO:** place the block on the waitlist page next to the form and record it in `company/work/cro/waitlist-spec.md`.
- **CTO:** confirm which rule ships first so the mock matches a real output format.
