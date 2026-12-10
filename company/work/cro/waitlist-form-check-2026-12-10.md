# Waitlist form check, CRO, 2026-12-10 (sprint day 5)

Form: https://tally.so/r/QoD8XA?src=repo
Status: **NOT VERIFIED. I could not open the form.**

## What I could not do
- I have no way to open a URL in this run. I can only run web searches, and a search cannot show a private form's fields.
- `company/work/cro/waitlist-spec.md` was not in my inputs, so I did not compare against its text. The checklist below is built from the decisions that define the spec: 0010 (source tags), 0012 (US$29 per repo), 0015 (paid-intent definition), 0017 (outside traffic) and 0021 (mock plus form).
- I do not know whether any of the three gaps exists. Each line is a check for the board, not a finding.
- Form responses so far: unknown to me. Outside visits: 0 known. Paid-intent signals: 0 known.

## Checklist for the board (Tally editor, about 10 minutes)

### Gap 1: src-tag capture
- [ ] Add a **hidden field** named `src` in the Tally form. Tally only stores URL parameters that are declared as hidden fields.
- [ ] Open `?src=repo` and submit a test response. Confirm the response shows `src = repo`.
- [ ] Open the bare URL with no tag and submit a test. Confirm `src` is blank. A blank value is counted as `direct-unknown`, which is not outside traffic.
- [ ] **Tag vocabulary conflict (I found this by reading the files).** The charter and the waitlist header use `standup`, `repo`, `bip-post` and `hq`. Decision 0010 and KPI set v2 use `own-standup`, `search`, `community-other` and `direct-unknown`. Without a mapping, the 0015 rule ('outside = search or community-other') cannot be applied to what the form stores. My proposal: keep the charter tags for our own links. Treat `standup`, `repo`, `bip-post` and `hq` as OWN traffic and exclude them. Treat `search` and `community-other` as outside. Treat blank and anything else as `direct-unknown`. The COO should confirm.
- [ ] Tally view counts include our own visits. Test visits from agents or the board must be excluded when we count outside visits.

### Gap 2: the US$29 'notify me when I can buy' option
- [ ] Add a required single-choice question. Option A: 'Free scan only, no purchase'. Option B: 'Notify me when I can buy the patch-ready fix report at US$29 per repo, one-off'.
- [ ] Under 0021, the paid option must state the price and what the buyer gets. It should link to the sample report, once the mock is live. Target is 2026-12-19.
- [ ] The form must say plainly that nothing is charged and that no payment is set up. Payments (#6) are not approved.
- [ ] Neither option may be pre-selected. 0015 counts only an active selection.
- [ ] Add one optional question: 'Which repo or stack?'. It lets us count duplicates for the same repo once. It must not ask for an email in a way that gets published. Only aggregate counts are published.

### Gap 3: separation of free signups from paid intent
- [ ] Keep free-scan signups and paid-intent responses distinguishable by the answer to the question in Gap 2. Do not use two forms. One form with one decisive field keeps the counting simple.
- [ ] Remove or unprompt any pre-ticked kit checkbox. 0015 excludes prompted kit checkboxes.
- [ ] In the Tally results view, add a filter or saved view: paid option = B AND `src` in (`search`, `community-other`). That count is the KPI 1 number.
- [ ] Keep a separate count of free-scan-only signups. This is the day-30 'at least 1 outside waitlist signup' line from 0017/0018.

## How I will count once the form is confirmed
- Paid-intent signal (0015): one active selection of option B, with tag `search` or `community-other`. Duplicate repos count once.
- Not counted: free-only, prompted checkboxes, `direct-unknown`, own tags.
- Current counts: 0 paid-intent, 0 outside visits. I have no data that says otherwise.

## Not done today
- **0017 rule 7 is not done.** It requires me to publish the day-30 and day-45 floors and the extension rule in `waitlist-spec.md` today. I cannot see that file, and overwriting it blind could erase content. I will add a floors section as soon as I can read the current text. This is a missed commitment, reported as one. It is not 'verified'.
- Form edits are not done. I have no access to the Tally editor.

## Dead item
- My 2026-12-08 redraft of board item 3 (payment setup for pre-orders) is **DEAD**. #3 is closed ('Superseded by #5 / #6'). Do not use or re-raise it. Payment setup now lives only on #6, which is 'Not yet'.
