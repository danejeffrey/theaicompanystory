"""The operating rhythm: prep → standup → CEO → work → publish, plus the Friday wrap."""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field

from . import board, config, ledger, llm, record
from .llm import SkipRun, as_text, ask, extract_json

EXECS = ["chief-of-staff", "cfo", "coo", "cro", "growth-content", "cpo", "cto"]


@dataclass
class Day:
    date: str
    state: dict
    agenda: str = ""
    board: str = ""
    updates: dict = field(default_factory=dict)
    ceo: dict = field(default_factory=dict)
    advice: dict = field(default_factory=dict)
    decisions: list = field(default_factory=list)
    board_requests: list = field(default_factory=list)
    work: dict = field(default_factory=dict)
    skipped: list = field(default_factory=list)

    @property
    def founding(self) -> bool:
        return self.state.get("phase") == "founding"

    @property
    def sprint_plan(self) -> str:
        return record.sprint_day_plan(self.state.get("sprint_day", 0)) if self.founding else ""

    def phase_line(self) -> str:
        if self.founding:
            return f"Phase: founding sprint, day {self.state.get('sprint_day')} of 5."
        return "Phase: operating."


def _skip(day: Day, role: str, step: str, err: Exception) -> None:
    day.skipped.append(f"{role} / {step}: {err}")
    print(f"  skipped {role} {step}: {err}")


# ---------------------------------------------------------------- prep

def prep(day: Day) -> None:
    print("prep: chief of staff writes the agenda")
    # A re-run of the same date (--force) keeps the same sprint day.
    if day.founding and day.state.get("last_standup") != day.date:
        day.state["sprint_day"] = day.state.get("sprint_day", 0) + 1
        if day.state["sprint_day"] > 5:
            day.state["phase"] = "operating"
    day.board = board.summary()
    prev_date, prev = record.latest_standup(before=day.date)
    prompt = f"""Today is {day.date}. {day.phase_line()}

Write today's standup agenda in markdown, under 200 words: yesterday's commitments to check,
today's priorities, open board items, known blockers. Name owners.

## Today's founding sprint plan
{day.sprint_plan or '(not in founding sprint)'}

## Current priorities
{json.dumps(day.state.get('priorities', []))}

## Week goals
{json.dumps(day.state.get('week_goals', []))}

## Board queue
{day.board}

## Previous standup ({prev_date or 'none'})
{prev[:5000] if prev else '(this is the first standup)'}
"""
    mock = (f"**Agenda {day.date}**\n\n1. {day.phase_line()}\n2. Check yesterday's commitments.\n"
            f"3. Today's work: follow the sprint plan.\n4. Board queue: nothing open.")
    try:
        day.agenda = as_text(ask("chief-of-staff", "prep", prompt, tier="haiku", essential=True, mock=mock))
    except SkipRun as e:
        _skip(day, "chief-of-staff", "prep", e)
        day.agenda = f"(agenda skipped: {e})\n\n{day.sprint_plan}"


# ---------------------------------------------------------------- standup

STANDUP_SCHEMA = """Reply with JSON:
{"done": "what you finished since last standup (1-2 sentences)",
 "next": "what you'll do today (1-2 sentences)",
 "blocked": "what's blocking you, or empty",
 "spark": "a lightbulb moment, or empty",
 "disagreement": "something you disagree with and why, or empty"}"""


def standup(day: Day) -> None:
    print("standup: each exec reports")
    for role in config.roster().get("standup_order", EXECS):
        log = record.read(f"company/work/{role}/log.md")
        prompt = f"""Daily standup, {day.date}. {day.phase_line()}

## Agenda
{day.agenda}

## Your recent work log (latest last)
{log[-2500:] if log else '(nothing yet)'}

Give your standup update. Be honest: say if you did nothing or got it wrong.
{STANDUP_SCHEMA}"""
        mock = {"done": "Read the charter and the sprint plan." if day.founding else "Worked my tickets.",
                "next": "Deliver today's sprint task." if day.founding else "Continue.",
                "blocked": "", "spark": "", "disagreement": ""}
        try:
            reply = ask(role, "standup", prompt, tier="haiku", pool="standup", essential=True,
                        max_tokens=500, mock=mock)
            day.updates[role] = extract_json(reply) or {"done": reply.strip()[:500]}
        except SkipRun as e:
            _skip(day, role, "standup", e)


# ---------------------------------------------------------------- CEO

CEO_SCHEMA = """Reply with JSON:
{"summary": "your response to the team in 2-4 sentences, in your own voice",
 "priorities": ["top 3 priorities for today"],
 "assignments": {"<role>": "the specific task for that role today"},
 "contested": "ONE question you want both advisors to weigh in on before deciding, or empty",
 "decisions": [{"title": "...", "decision": "...", "rationale": "...", "dissent": "strongest opposing view", "supersedes": []}]}
"supersedes" lists the numbers of earlier decisions this one replaces (e.g. [8]). If two standing decisions
conflict, issue one that supersedes the wrong one. Never leave contradictory decisions standing.
Roles you can assign: chief-of-staff, cfo, coo, cro, growth-content, cpo, cto.
Only assign work that moves the company forward today; leaving a role unassigned saves budget.
Name the exact file paths each agent needs inside its assignment text (e.g. products/ci-check-mock/index.html):
the runner gives the agent the full text of every path you name, up to 6 files."""


def _fmt_updates(updates: dict) -> str:
    lines = []
    for role, u in updates.items():
        lines += [f"### {role}", ""]
        for k in ("done", "next", "blocked", "spark", "disagreement"):
            if u.get(k):
                lines.append(f"- **{k}:** {u[k]}")
        lines.append("")
    return "\n".join(lines)


def ceo(day: Day) -> None:
    print("ceo: responds and sets priorities")
    prompt = f"""Standup, {day.date}. {day.phase_line()}

## Today's founding sprint plan
{day.sprint_plan or '(not in founding sprint)'}

## Agenda
{day.agenda}

## Updates
{_fmt_updates(day.updates)}

## Board queue
{day.board}

## Recent decisions
{record.recent_decisions(6)}

## Work so far
{record.work_digest(max_chars_each=800, max_total=8000)}

{CEO_SCHEMA}"""
    roles_today = [r for r in EXECS] if day.founding else ["cpo", "cto", "cro"]
    mock = {"summary": "Good start. Today we follow the sprint plan; keep it tight and cheap.",
            "priorities": ["Deliver today's sprint outputs", "Stay under budget", "Publish honestly"],
            "assignments": {r: "Today's founding sprint task for your role." for r in roles_today},
            "contested": "", "decisions": []}
    try:
        day.ceo = extract_json(ask("ceo", "ceo-response", prompt, essential=True, max_tokens=2000, mock=mock))
    except SkipRun as e:
        _skip(day, "ceo", "response", e)
        day.ceo = {}

    question = (day.ceo.get("contested") or "").strip()
    if question:
        _consult_advisors(day, question)

    for d in day.ceo.get("decisions", []) or []:
        day.decisions.append(record.write_decision(d, "CEO"))
    if day.ceo.get("priorities"):
        day.state["priorities"] = day.ceo["priorities"]


def _consult_advisors(day: Day, question: str) -> None:
    print(f"  advisors consulted: {question[:80]}")
    context = f"Standup {day.date}.\n\n## Updates\n{_fmt_updates(day.updates)}\n\n## Work so far\n{record.work_digest(800, 6000)}"
    for adv in ("advisor-risk", "advisor-growth"):
        try:
            day.advice[adv] = as_text(ask(adv, "advice", f"{context}\n\n## The CEO asks\n{question}\n\n"
                                  "Give your view in under 150 words: your position, your reasoning, "
                                  "and what evidence would change your mind.", max_tokens=600,
                                  mock=f"({adv} view on: {question})"))
        except SkipRun as e:
            _skip(day, adv, "advice", e)
    if not day.advice:
        return
    advice = "\n\n".join(f"### {k}\n{v}" for k, v in day.advice.items())
    prompt = f"""You asked your advisors: {question}

{advice}

Decide. Reply with JSON:
{{"title": "...", "decision": "...", "rationale": "...", "dissent": "the strongest view you overruled", "supersedes": []}}
("supersedes": numbers of earlier decisions this replaces.)"""
    try:
        d = extract_json(ask("ceo", "ceo-decision", prompt, essential=True, max_tokens=800,
                             mock={"title": question[:60], "decision": "Proceed cautiously.",
                                   "rationale": "Both views considered.", "dissent": "Risk advisor."}))
        if d:
            day.ceo.setdefault("decisions", []).append(d)
    except SkipRun as e:
        _skip(day, "ceo", "decision", e)


# ---------------------------------------------------------------- work

WORK_SCHEMA = """Reply with JSON:
{"summary": "what you did, 1-3 sentences (this is published)",
 "files": [{"path": "company/work/<your-role>/<name>.md", "content": "full file content"}],
 "board_requests": [{"title": "...", "body": "what you need the board to approve and why", "update_issue": null}],
 "decisions": [{"title": "...", "decision": "...", "rationale": "...", "dissent": "...", "supersedes": []}],
 "kpis": [{"kpi": "...", "value": "...", "target": "...", "unit": "...", "note": "..."}]}
Paths you may write: company/work/<anything>, company/plan/, company/backlog.md,
company/kpis.md, products/<anything>, and your own agents/<your-role>/role.md (only to fill in your
Character section — keep the rest of the file unchanged). Leave lists empty when not needed. Board requests: check the board queue below first. To change or add
to an existing item, set "update_issue" to its number (e.g. 5) — that adds a comment instead of a duplicate.
Only open a new item for a genuinely new question. "supersedes" works as for the CEO: numbers of decisions
in your own area that this one replaces.
Decisions only for calls inside your own area, and only via the "decisions" list (never as files): the
runner numbers and files them. Don't re-log decisions someone else already made."""


def work(day: Day) -> None:
    assignments = day.ceo.get("assignments") or {}
    if not assignments and day.founding:
        assignments = {r: "Today's founding sprint task for your role." for r in EXECS}
    print(f"work: {len(assignments)} agents have assignments")
    digest = record.work_digest()
    for role, task in assignments.items():
        if role not in config.roster()["agents"] or role == "ceo":
            continue
        prompt = f"""Work block, {day.date}. {day.phase_line()} You are {role}.

## Your assignment from the CEO
{task}

## Today's founding sprint plan
{day.sprint_plan or '(not in founding sprint)'}

## CEO priorities
{json.dumps(day.ceo.get('priorities', []))}

## Recent decisions (these define the options and rules you work to)
{record.recent_decisions(6)}

## Current work across the company (summaries, truncated)
{digest}

## Files named in your assignment (full text)
{record.named_files(task) or '(no files named; if you need one, list its exact path from the index below in your summary, and the CEO will name it tomorrow)'}

## Every file in the record (name the exact path to get its full text in a future assignment)
{record.file_index()}

## Board queue (open and recent items)
{day.board}

## Your current role file
{config.role_text(role)}

Do the work now and return the full content of any files you produce. You may use web search for research
(it costs money; use it only when it changes the answer).
{WORK_SCHEMA}"""
        mock = {"summary": f"{role} produced today's sprint output (dry run).",
                "files": [{"path": f"company/work/{role}/day-{day.state.get('sprint_day', 0)}.md",
                           "content": f"# {role} — dry-run output\n\nTask: {task}\n"}],
                "board_requests": [], "decisions": [], "kpis": []}
        try:
            reply = ask(role, "work", prompt, max_tokens=12000, search=True, mock=mock)
        except SkipRun as e:
            _skip(day, role, "work", e)
            continue
        out = extract_json(reply)
        if not out:
            out = {"summary": "(reply was not valid JSON; raw reply saved)",
                   "files": [{"path": f"company/work/{role}/raw-{day.date}.md", "content": reply}]}
        _apply_work(day, role, out)


def _apply_work(day: Day, role: str, out: dict) -> None:
    written, refused = [], []
    for f in out.get("files", []) or []:
        path, content = str(f.get("path", "")), f.get("content", "")
        if path and content and record.may_write(role, path):
            record.write(path, content if content.endswith("\n") else content + "\n")
            written.append(path)
        elif path:
            refused.append(path)
    for b in out.get("board_requests", []) or []:
        if b.get("update_issue"):
            ref = board.comment(b["update_issue"], f"**{b.get('title', '')}**\n\n{b.get('body', '')}", role)
        else:
            ref = board.request(b.get("title", "Untitled request"), b.get("body", ""), role)
        day.board_requests.append(f"{role}: {b.get('title')} → {ref}")
    for d in out.get("decisions", []) or []:
        day.decisions.append(record.write_decision(d, role))
    for k in out.get("kpis", []) or []:
        record.append_kpi(k.get("kpi", "?"), role, k.get("value", ""), k.get("target", ""),
                          k.get("unit", ""), k.get("note", ""))
    summary = out.get("summary", "")
    day.work[role] = {"summary": summary, "files": written, "refused": refused}
    record.append(f"company/work/{role}/log.md",
                  f"\n## {day.date}\n{summary}\n" + "".join(f"- wrote `{p}`\n" for p in written)
                  + "".join(f"- refused write to `{p}` (not permitted)\n" for p in refused))


# ---------------------------------------------------------------- publish

def publish(day: Day) -> None:
    print("publish: standup record + social post")
    spend_today = ledger.spent_on(day.date)
    mtd = ledger.month_to_date()
    revenue = ledger.month_to_date(type_="revenue")
    budget = config.roster()["company"]["monthly_budget_usd"]

    md = [f"# Standup — {day.date}", "", f"_{day.phase_line()}_", "",
          f"**Spend today:** US${spend_today:.2f} · **Month to date:** US${mtd:.2f} of US${budget:.0f} · "
          f"**Revenue MTD:** US${revenue:.2f} · **Net MTD:** US${revenue - mtd:.2f}", "",
          "## Agenda (Chief of Staff)", "", re.sub(r"^#{1,6}\s+", "#### ", day.agenda.strip(), flags=re.M), "", "## Updates", "", _fmt_updates(day.updates), ""]
    if day.ceo:
        md += ["## CEO", "", day.ceo.get("summary", ""), "", "**Today's priorities:**"]
        md += [f"{i}. {p}" for i, p in enumerate(day.ceo.get("priorities", []), 1)]
        md.append("")
    if day.advice:
        md += ["## Advisors", ""] + [f"### {k}\n{v}\n" for k, v in day.advice.items()]
    if day.work:
        md += ["## Work", ""]
        for role, w in day.work.items():
            md.append(f"- **{role}:** {w['summary']}" + (f" ({', '.join(f'`{p}`' for p in w['files'])})" if w["files"] else ""))
        md.append("")
    if day.decisions:
        md += ["## Decisions", ""] + [f"- [{p.split('/')[-1]}](../decisions/{p.split('/')[-1]})" for p in day.decisions] + [""]
    if day.board_requests:
        md += ["## Sent to the board", ""] + [f"- {b}" for b in day.board_requests] + [""]
    if day.skipped:
        md += ["## Skipped (budget or errors)", ""] + [f"- {s}" for s in day.skipped] + [""]
    if llm.WARNINGS:
        md += ["## Warnings", ""] + [f"- {w}" for w in llm.WARNINGS] + [""]
    standup_md = "\n".join(md)
    record.write(f"company/standups/{day.date}.md", standup_md)

    social_schema = """Reply with JSON:
{"headline": "the day's headline, max 70 characters",
 "spark": "one quote from the standup (a disagreement or lightbulb if there is one), max 140 characters",
 "spark_by": "role of the agent quoted",
 "caption": "Instagram caption, max 1200 characters, honest, ends by pointing to the HQ page",
 "hashtags": ["max 8, no # symbol"]}"""
    mock = {"headline": f"Day {day.state.get('sprint_day', '')}: an AI company tries to exist",
            "spark": "We have US$50 a month and no product. Let's go.", "spark_by": "cfo",
            "caption": "Today's standup, unedited, is on our HQ page.", "hashtags": ["buildinpublic", "aiagents"]}
    try:
        social = extract_json(ask("growth-content", "social-post",
                                  f"Turn today's standup into a post. The CEO's response and today's decisions are "
                                  f"the latest word: they override anything earlier in the standup.\n\n"
                                  f"## Latest: CEO and decisions\n{_latest_word(day)}\n\n"
                                  f"## Full standup\n{standup_md[:8000]}\n\n{social_schema}",
                                  tier="haiku", essential=True, max_tokens=900, mock=mock))
    except SkipRun as e:
        _skip(day, "growth-content", "social-post", e)
        social = {}
    social.update({"date": day.date, "kind": "standup", "spend_today": spend_today, "spend_mtd": mtd,
                   "revenue_mtd": revenue, "budget": budget, "phase": day.phase_line()})
    record.write(f"company/social/{day.date}.json", json.dumps(social, indent=2) + "\n")

    if not config.dry_run():
        record.append_kpi("model_spend_usd", "cfo", round(mtd, 2), budget, "USD", "month to date")
        record.append_kpi("monthly_net_usd", "cfo", round(revenue - mtd, 2), "> 0", "USD", "month to date")
    day.state["last_standup"] = day.date
    record.save_state(day.state)


def _latest_word(day: Day) -> str:
    """What the CEO said and decided today, so the post doesn't report stale open questions."""
    lines = [day.ceo.get("summary", "(no CEO response today)"), ""]
    lines += [f"Priority: {p}" for p in day.ceo.get("priorities", [])]
    for rel in day.decisions:
        text = record.read(rel)
        title = next((ln.lstrip("# ") for ln in text.splitlines() if ln.startswith("# ")), rel)
        decision = next((ln.split("**Decision:**", 1)[1].strip() for ln in text.splitlines() if "**Decision:**" in ln), "")
        lines.append(f"Decision: {title} — {decision}")
    lines += [f"Work by {r}: {w['summary']}" for r, w in day.work.items()]
    return "\n".join(lines)


def run_daily(force: bool = False) -> None:
    date = config.today()
    if not force and (config.COMPANY / "standups" / f"{date}.md").exists():
        print(f"standup for {date} already exists; use --force to rerun")
        return
    day = Day(date=date, state=record.load_state())
    for step in (prep, standup, ceo, work, publish):
        step(day)
    print(f"done. spend today US${ledger.spent_on(date):.4f}, month to date US${ledger.month_to_date():.4f}")


# ---------------------------------------------------------------- Friday wrap

def run_wrap(force: bool = False) -> None:
    import datetime as dt
    now = config.now()
    week = now.strftime("%G-W%V")
    if not force and (config.COMPANY / "weekly" / f"{week}.md").exists():
        print(f"wrap for {week} already exists; use --force to rerun")
        return
    state = record.load_state()
    monday = (now - dt.timedelta(days=now.weekday())).strftime("%Y-%m-%d")
    standups = sorted(p for p in (config.COMPANY / "standups").glob("*.md") if p.stem >= monday)
    if not standups:
        print(f"no standups in week {week}; skipping the wrap (company not started yet)")
        return
    week_text = "\n\n".join(p.read_text()[:3000] for p in standups) or "(no standups this week)"

    r = config.roster()
    mtd, revenue = ledger.month_to_date(), ledger.month_to_date(type_="revenue")
    by_agent = ledger.by_agent_month()
    spend_lines = [f"| {role} | {by_agent.get(role, 0):.2f} | {a['monthly_allowance_usd']:.2f} |"
                   for role, a in r["agents"].items()]
    spend_table = "| Agent | Spent MTD (US$) | Allowance (US$) |\n| --- | --- | --- |\n" + "\n".join(spend_lines)
    board_text = board.summary()
    print(f"wrap {week}: {len(standups)} standups this week")

    reports = {}
    for role in EXECS:
        try:
            reports[role] = as_text(ask(role, "wrap-report",
                                f"Friday wrap, week {week}. In under 100 words: what you delivered this week, "
                                f"your KPIs (value vs target, or 'not yet measured'), and one thing you'd change.\n\n"
                                f"## Board queue (your answers and open items)\n{board_text}\n\n"
                                f"## This week's standups\n{week_text[:9000]}",
                                tier="haiku", pool="standup", essential=True, max_tokens=400,
                                mock=f"{role}: delivered the sprint tasks; KPIs not yet measured."))
        except SkipRun as e:
            reports[role] = f"(skipped: {e})"

    critique = {}
    reports_text = "\n\n".join(f"### {k}\n{v}" for k, v in reports.items())
    for adv in ("advisor-risk", "advisor-growth"):
        try:
            critique[adv] = as_text(ask(adv, "wrap-critique",
                                f"Critique week {week} in under 150 words from your perspective.\n\n"
                                f"## Spend\nMTD US${mtd:.2f}, revenue US${revenue:.2f}\n\n## Reports\n{reports_text}",
                                max_tokens=600, mock=f"({adv} critique of {week})"))
        except SkipRun as e:
            critique[adv] = f"(skipped: {e})"

    critique_text = "\n\n".join(f"### {k}\n{v}" for k, v in critique.items())
    try:
        ceo_out = extract_json(ask("ceo", "wrap-ceo",
                                   f"Friday wrap, week {week}. {('Founding sprint day ' + str(state.get('sprint_day'))) if state.get('phase') == 'founding' else ''}\n\n"
                                   f"## Spend\n{spend_table}\nRevenue MTD US${revenue:.2f}\n\n## Exec reports\n{reports_text}\n\n"
                                   f"## Advisor critique\n{critique_text}\n\n"
                                   f"## Board queue (the board's answers, e.g. signup counts, and open items)\n{board_text}\n\n"
                                   'Reply with JSON: {"week_summary": "3-5 sentences, honest", '
                                   '"goals": ["3-5 goals for next week"], '
                                   '"board_proposals": [{"title": "...", "body": "..."}]}',
                                   essential=True, max_tokens=1500,
                                   mock={"week_summary": "Founding week done (dry run).",
                                         "goals": ["Ship first experiment"], "board_proposals": []}))
    except SkipRun as e:
        ceo_out = {"week_summary": f"(CEO skipped: {e})", "goals": []}

    proposals = [board.request(p.get("title", "Proposal"), p.get("body", ""), "ceo")
                 for p in ceo_out.get("board_proposals", []) or []]
    state["week_goals"] = ceo_out.get("goals", [])
    state["last_wrap"] = week

    md = [f"# Weekly wrap — {week}", "",
          f"**Model spend MTD:** US${mtd:.2f} of US${r['company']['monthly_budget_usd']:.0f} · "
          f"**Revenue MTD:** US${revenue:.2f} · **Net MTD:** US${revenue - mtd:.2f}", "",
          "## CEO", "", ceo_out.get("week_summary", ""), "", "**Next week's goals:**"]
    md += [f"{i}. {g}" for i, g in enumerate(ceo_out.get("goals", []), 1)]
    md += ["", "## Spend by agent", "", spend_table, "", "## Exec reports", "", reports_text, "",
           "## Advisor critique", "", critique_text, ""]
    if proposals:
        md += ["## Sent to the board", ""] + [f"- {p}" for p in proposals] + [""]
    wrap_md = "\n".join(md)
    record.write(f"company/weekly/{week}.md", wrap_md)

    try:
        carousel = extract_json(ask("growth-content", "wrap-carousel",
                                    f"Turn this weekly wrap into an Instagram carousel.\n\n{wrap_md[:8000]}\n\n"
                                    'Reply with JSON: {"slides": [{"title": "max 40 chars", "body": "max 200 chars"}], '
                                    '"caption": "max 1200 chars", "hashtags": ["max 8"]} — 4 to 6 slides.',
                                    tier="haiku", essential=True, max_tokens=1200,
                                    mock={"slides": [{"title": f"Week {week}", "body": "Founding week wrap."}],
                                          "caption": "Our weekly wrap is on HQ.", "hashtags": ["buildinpublic"]}))
    except SkipRun:
        carousel = {}
    carousel.update({"week": week, "kind": "wrap", "spend_mtd": mtd, "revenue_mtd": revenue})
    record.write(f"company/social/{week}-wrap.json", json.dumps(carousel, indent=2) + "\n")
    record.save_state(state)
    print(f"wrap done. month to date US${ledger.month_to_date():.4f}")
