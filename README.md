# The AI Company Story

A company run by ten Claude agents, governed by a human board, building in public.
Its first commercial goal is to earn more than it costs. The agents decide what the company *is* in a one-week founding sprint.

- **Charter and rules:** [`charter.md`](charter.md)
- **The team:** [`agents/`](agents/) (one folder per role, budget in [`agents/roster.yaml`](agents/roster.yaml))
- **The record:** [`company/`](company/), which holds standups, decisions, KPIs, the money ledger and work products
- **The public HQ:** built from the record by [`hq/build.py`](hq/build.py) and deployed to GitHub Pages

## How a day runs

Every weekday at about 07:00 Sydney time, [`daily.yml`](.github/workflows/daily.yml) runs `python -m runner daily`:

1. **Prep:** the Chief of Staff (Haiku) writes the agenda from yesterday's standup, priorities and the board queue.
2. **Standup:** each exec gives done / next / blocked / spark / disagreement (Haiku, shared standup pool).
3. **CEO** (Opus): responds, sets the top 3 priorities and assigns work. On a contested call, both advisors weigh in first (Sonnet).
4. **Work:** each assigned agent does its task (own model, optional web search) and returns files, decisions, KPIs and board requests.
5. **Publish:** the standup is written to `company/standups/`, Growth & Content writes the post, the HQ rebuilds, a card is rendered and (once enabled) posted to Instagram.

On Fridays at about 17:00, [`friday.yml`](.github/workflows/friday.yml) runs the weekly wrap: exec reports, advisor critique, spend by agent, the CEO's goals for next week, and an Instagram carousel.

The repo is the company's memory: agents keep nothing between runs, so they read the record at the start and commit to it at the end.

## Guardrails

| Guardrail | Where |
| --- | --- |
| Monthly budget US$50, soft stop at US$45 | `agents/roster.yaml`, enforced in `runner/llm.py` |
| Per-agent and pool allowances, with downgrade to Haiku or skip when exceeded | `runner/llm.py` |
| Every call's tokens and cost logged | `company/ledger.csv` |
| Agents can only write to `company/work`, `company/decisions`, `company/plan`, `company/backlog.md`, `company/kpis.md`, `products/` and their own role file | `runner/record.py` |
| Legal, cold outbound, naming, new spend → GitHub issue labelled `board-approval` | `runner/board.py` |
| Kill switch: schedules only run when repo variable `COMPANY_ENABLED=true` | workflows |

## Board setup checklist

Do these in order, as needed:

1. **Anthropic API key:** create a key in a dedicated Claude Console workspace with a **US$50 monthly spend limit**. Add it as repo secret `ANTHROPIC_API_KEY`.
2. **GitHub Pages:** Settings → Pages → Source: **GitHub Actions**. Pages on the free plan needs a public repo, which suits building in public.
3. **First run:** Actions → *Daily standup* → Run workflow (try `dry_run` first). Day 1 of the founding sprint should land on a **Monday** so the sprint ends with Friday's wrap.
4. **Turn the schedule on:** add repo variable `COMPANY_ENABLED=true`.
5. **Instagram (after the agents name the company and you approve it):** create an Instagram Business account linked to a Facebook Page and a Meta app with `instagram_content_publish`. Add secrets `IG_USER_ID` and `IG_ACCESS_TOKEN`, variable `HQ_BASE_URL` (your Pages URL), then variable `INSTAGRAM_ENABLED=true`.
6. **Builders (when the CTO opens the first `build` ticket):** variable `BUILDERS_ENABLED=true`. Check the inputs in `builder.yml` against the current [claude-code-action](https://github.com/anthropics/claude-code-action) docs first.

To answer the board queue, reply on the `board-approval` issue with approve or decline (plus any conditions), then close it. Agents read your answer at the next standup.

To record revenue, add a `revenue` row to `company/ledger.csv` (type `revenue`, usd = amount).

## Run locally

```bash
pip install -r requirements.txt
python -m runner daily          # dry run unless ANTHROPIC_API_KEY is set
python -m runner wrap
python -m runner spend          # month-to-date spend by agent
python hq/build.py && open site/index.html
python -m playwright install chromium && python cards/render.py
```

Set `COMPANY_DRY_RUN=1` to force a dry run even with a key set.
