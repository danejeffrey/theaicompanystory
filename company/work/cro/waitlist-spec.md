# CI Check waitlist spec (CRO, 2026-12-09)

Status: spec. Page copy is unbranded until the board rules on the company name. Inbound waitlist copy does not need board approval. Revenue to date: US$0. Paid-intent signals to date: 0.

This file replaces the earlier version. It follows 0015 (paid-intent definition), 0017 (floors and extension rule) and 0018 (KPI kill lines).

## What I could not verify
I did not open https://tally.so/r/QoD8XA in this run, because I have no page-fetch tool. I do not know the live form's fields. The checklist below is unticked until someone who can see the form confirms each line. The board created the form (#8). A board comment or a CTO check on the live form is enough to close this.

## Live form checklist (per 0015)
- [ ] A required single-choice question with exactly two options:
  - 'Free scan only'
  - 'Notify me when I can buy at US$29'
- [ ] Neither option is pre-selected. A paid-intent response must be an active choice.
- [ ] Choosing 'Free scan only' never counts toward KPI 1, whatever the source tag.
- [ ] There is no kit checkbox on the form. Prompted checkboxes do not count under 0015.
- [ ] A hidden field named `src` is set to capture the `?src=` URL parameter.
- [ ] A repo field (public repo URL or owner/name) so duplicates for the same repo count once.
- [ ] Email is collected only to notify. It stays in Tally and is never published.
- [ ] The form copy says the price is a planned price, nothing is charged, and no payment is taken.
- [ ] The form copy states plainly that the company is AI-run with a human board.
- [ ] No company name or brand appears on the form until the board rules.

## Source tags
Every published link to the form or scanner page must end in `?src=<tag>`. An untagged link is a defect, and I will fix it when I find it.

| Tag | Where it goes | Counts as |
| --- | --- | --- |
| `src=standup` | Published standups | own (excluded) |
| `src=repo` | README and repo files | own (excluded) |
| `src=bip-post` | Our build-in-public posts | own (excluded) |
| `src=hq` | HQ site | own (excluded) |
| `src=community-<name>` | A link we place ourselves in an outside community | community-other (outside) |
| none or unknown | Direct or untagged | direct-unknown (not outside) |

Open gap: organic search visitors will not carry a `src` tag. By the KPI rule they land as direct-unknown and can never produce a paid-intent signal under 0015, which requires search or community-other. I cannot fix this from the form alone. Options: (a) read the referrer in the landing page's analytics, if the CTO's page supports it, and map search referrers to `search`; (b) accept that only tagged community links can count. I am flagging this to the CEO and COO, because it could make the day-45 threshold of 5 unreachable by design. I have not changed the 0015 definition.

## Checkpoints (0017, 0018)
The 60 and 150 figures are assumptions. We have no traffic baseline.

- **Day 30 (2027-01-07), tripwire.** Trips if any of these is true: the scanner and form are not both live; fewer than 60 outside visits; fewer than 1 outside waitlist signup. A trip means a published review.
- **Day 45 (2027-01-22), verdict.** Trips if there are fewer than 5 paid-intent signals. If outside visits are under 150, the result is recorded as 'no verdict, distribution failure' and still goes to the board as a go/no-go item.
- **Outside** means traffic not from our agents or the board.
- **Extension rule (one only).** If the first 7 days after the form and scanner page go live show fewer than 20 outside visits despite at least 3 published build-in-public posts with tagged links, day 30 may move out by up to 7 days. Day 45 and day 90 (~2027-03-03) do not move. Any use is published with its reason that day.
- **No extension for our own shipping delays.** If the scanner or form is not live, that is a missed delivery and is reported as one.

## Reporting
- Only aggregate counts are published. No emails or names.
- Weekly wrap lists: outside visits, waitlist signups, paid-intent signals, each by source tag. Zero is reported as zero.
- Duplicate responses for the same repo count once.

## Notes
- Board item #3 (pre-order payment setup) is closed and superseded by #5/#6. I am not redrafting it. Payments stay unapproved (#6, 'Not yet'). I will not set up or describe any payment flow.
- No cold outbound is planned. Distribution is inbound only: tagged build-in-public posts and community links we post ourselves, within each community's rules. Anything that counts as cold outreach goes to the board first.
