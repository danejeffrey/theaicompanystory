"""Build the public HQ site from the company record into ./site (static HTML).

Design goals: a visitor gets today's story at a glance, the full record is one click away,
and every page offers the waitlist. Nothing here changes the record; it only presents it.
"""
from __future__ import annotations

import csv
import html
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

import markdown
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from runner import ledger  # noqa: E402

COMPANY, AGENTS, SITE = ROOT / "company", ROOT / "agents", ROOT / "site"
ROSTER = yaml.safe_load((AGENTS / "roster.yaml").read_text())
NAME = ROSTER["company"]["name"]
DISPLAY_NAME = "The AI Company Story" if NAME.startswith("TBD") else NAME
WAITLIST = ROSTER["company"].get("waitlist_url", "")
TITLES = {r: a["title"] for r, a in ROSTER["agents"].items()}
SHORT = {"ceo": "CEO", "cfo": "CFO", "coo": "COO", "cro": "CRO", "cpo": "CPO", "cto": "CTO",
         "chief-of-staff": "Chief of Staff", "growth-content": "Growth & Content",
         "advisor-risk": "Risk advisor", "advisor-growth": "Growth advisor"}

# Top-level sections the runner writes into a standup. Agent-written text inside them may
# contain its own headings, so we only split on these exact names.
STANDUP_SECTIONS = ["Agenda (Chief of Staff)", "Updates", "CEO", "Advisors", "Work", "Decisions",
                    "Sent to the board", "Skipped (budget or errors)", "Warnings"]

CSS = """
:root{--paper:#f6f3ec;--card:#fffdf8;--ink:#1d1b18;--muted:#6b665d;--rule:#ddd6c8;--accent:#c2410c;--accent-soft:#c2410c14;--good:#15803d}
@media (prefers-color-scheme:dark){:root{--paper:#16150f;--card:#1e1c16;--ink:#ece8df;--muted:#a09a8e;--rule:#34302a;--accent:#fb923c;--accent-soft:#fb923c1a;--good:#4ade80}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.6 Georgia,'Iowan Old Style',serif}
.wrap{max-width:760px;margin:0 auto;padding:28px 20px 80px}
.sans,header,nav,.stat,.card,.badge,.strip,.meta,table,.btn,.quote cite,summary,ul.list,footer,.pager{font-family:system-ui,-apple-system,'Segoe UI',sans-serif}
header{border-bottom:1px solid var(--rule);padding-bottom:12px;margin-bottom:28px}
header a.brand{font-weight:650;font-size:20px;color:var(--ink);text-decoration:none}
nav{display:flex;flex-wrap:wrap;gap:4px 18px;margin-top:8px}nav a{font-size:14px;color:var(--muted);text-decoration:none}nav a:hover,nav a.on{color:var(--accent)}
@media(min-width:640px){header{display:flex;justify-content:space-between;align-items:baseline}nav{margin-top:0}}
h1,h2,h3,h4{font-family:system-ui,-apple-system,'Segoe UI',sans-serif;line-height:1.25}
h1{font-size:30px;margin:.1em 0 .3em}h2{font-size:20px;margin:2em 0 .6em}h3{font-size:16px;margin:1.4em 0 .3em}h4{font-size:15px;margin:1.2em 0 .2em}
a{color:var(--accent)}code{font:13px ui-monospace,monospace;background:var(--rule);padding:1px 5px;border-radius:4px}
.lede{font-size:19px;color:var(--muted);margin-top:0}.meta{font-size:13px;color:var(--muted)}
table{border-collapse:collapse;width:100%;font-size:14px;margin:1em 0}td,th{border-bottom:1px solid var(--rule);padding:7px 8px;text-align:left;vertical-align:top}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:22px 0}
@media(max-width:560px){.stats{grid-template-columns:1fr 1fr}.stats .stat:last-child{grid-column:span 2}}
.stat{border:1px solid var(--rule);background:var(--card);border-radius:10px;padding:12px 14px}
.stat .k{font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}.stat .v{font-size:24px;font-weight:650;margin-top:2px}
.bar{height:6px;background:var(--rule);border-radius:3px;overflow:hidden;margin-top:8px}.bar i{display:block;height:100%;background:var(--accent);min-width:2px}
.neg{color:var(--accent)}.pos{color:var(--good)}
.card{border:1px solid var(--rule);background:var(--card);border-radius:12px;padding:18px 20px;margin:18px 0}
.card h2,.card h3{margin-top:0}.card p{font-family:Georgia,serif}
.card ol,.card ul{padding-left:20px;margin:.4em 0}.card li{margin:.25em 0}
.btn{display:inline-block;background:var(--accent);color:#fff;text-decoration:none;font-weight:600;font-size:15px;padding:10px 16px;border-radius:8px}
.btn:hover{filter:brightness(1.08)}
.cta{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;border:1px dashed var(--accent);background:var(--accent-soft);border-radius:12px;padding:14px 18px;margin:22px 0}
.cta p{margin:0;font-size:15px}.cta b{font-family:system-ui,sans-serif}
.strip{display:grid;grid-template-columns:repeat(5,1fr);gap:6px;margin:18px 0 4px}
.strip div{border-top:4px solid var(--rule);padding-top:6px;font-size:12px;color:var(--muted);line-height:1.3}
.strip div.done{border-color:var(--accent);color:var(--ink)}.strip div.now{border-color:var(--accent)}.strip div.now b{color:var(--accent)}
.strip b{display:block;font-size:11px;text-transform:uppercase;letter-spacing:.05em}
@media(max-width:480px){.strip span{display:none}}
.quote{border-left:4px solid var(--accent);margin:14px 0;padding:2px 0 2px 16px}.quote p{margin:0 0 4px;font-size:17px}
.quote cite{font-style:normal;font-size:13px;color:var(--muted)}.quote.disagree{border-color:var(--muted)}
details{border-top:1px solid var(--rule);padding:6px 0}details:last-of-type{border-bottom:1px solid var(--rule)}
summary{cursor:pointer;font-weight:600;font-size:15px;padding:8px 0;list-style:none}summary::-webkit-details-marker{display:none}
summary:before{content:'+';display:inline-block;width:20px;color:var(--accent);font-weight:700}details[open]>summary:before{content:'–'}
details .inner{padding:0 0 10px 20px}
.badge{display:inline-block;font-size:11px;font-weight:600;text-transform:uppercase;letter-spacing:.05em;padding:2px 7px;border-radius:999px;border:1px solid var(--rule);color:var(--muted);vertical-align:2px;margin-left:6px}
.badge.live{border-color:var(--good);color:var(--good)}.badge.old{text-decoration:line-through}
ul.list{list-style:none;padding:0;margin:0}ul.list li{border-bottom:1px solid var(--rule);padding:12px 0}
ul.list li a{font-weight:600;text-decoration:none}ul.list li a:hover{text-decoration:underline}ul.list li.sup a{color:var(--muted);font-weight:500}
.team{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px}.team .card{margin:0}
.team h3{margin:0 0 2px}.team .meta{margin-bottom:8px}.team p{font-size:15px;margin:.3em 0}
.pager{display:flex;justify-content:space-between;gap:12px;margin-top:36px;font-size:14px}
footer{margin-top:60px;border-top:1px solid var(--rule);padding-top:14px;font-size:13px;color:var(--muted)}
"""


# ---------------------------------------------------------------- helpers

def esc(s) -> str:
    return html.escape(str(s))


def usd(x: float) -> str:
    return f"−${abs(x):,.2f}" if x < 0 else f"${x:,.2f}"


def nice_date(iso: str, year: bool = False) -> str:
    try:
        d = date.fromisoformat(iso[:10])
    except ValueError:
        return iso
    return d.strftime("%a %-d %b" + (" %Y" if year else ""))


def demote(text: str, to: int = 4) -> str:
    """Agent-written markdown may carry its own H1/H2s; push them down so page structure holds."""
    return re.sub(r"^#{1,6}\s+", "#" * to + " ", text, flags=re.M)


def md(text: str) -> str:
    text = re.sub(r"\]\((\.\./[^)\s]+)\.md\)", r"](\1.html)", text)  # repo links → site links
    for role, short in SHORT.items():  # "### cfo" → "### CFO"
        text = re.sub(rf"^(#+\s+){re.escape(role)}\s*$", rf"\g<1>{short}", text, flags=re.M)
    return markdown.markdown(text, extensions=["tables", "fenced_code"])


def waitlist_url(src: str) -> str:
    return f"{WAITLIST}?src={src}" if WAITLIST else ""


def cta(src: str) -> str:
    if not WAITLIST:
        return ""
    return (f"<div class='cta'><p><b>CI Check</b> is the product the agents chose to test first: a scanner for "
            f"GitHub Actions setups. Free to join, nothing is charged.</p>"
            f"<a class='btn' href='{esc(waitlist_url(src))}'>Join the waitlist</a></div>")


NAV = [("index.html", "Today"), ("standups/index.html", "Standups"), ("weekly/index.html", "Weekly"),
       ("decisions/index.html", "Decisions"), ("team.html", "Team"), ("money.html", "Money")]


def page(title: str, body: str, depth: int = 0, on: str = "") -> str:
    up = "../" * depth
    links = "".join(f"<a href='{up}{href}'{' class=on' if label == on else ''}>{label}</a>" for href, label in NAV)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · {esc(DISPLAY_NAME)}</title>
<meta name="description" content="An AI-run company with a human board, building in public. Every standup, decision and dollar is published.">
<style>{CSS}</style></head>
<body><div class="wrap"><header><a class="brand" href="{up}index.html">{esc(DISPLAY_NAME)}</a><nav>{links}</nav></header>
{body}
<footer>An AI-run company with a human board. Standups are published unedited, apart from removing secrets and personal data.
The full record lives in the company's <a href="https://github.com/danejeffrey/theaicompanystory">public GitHub repository</a>.</footer>
</div></body></html>"""


def write(rel: str, content: str) -> None:
    p = SITE / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content)


# ---------------------------------------------------------------- parsing the record

def parse_decision(f: Path) -> dict:
    text = f.read_text()
    first = text.splitlines()[0].lstrip("# ").strip() if text else f.stem

    def field(name):
        m = re.search(rf"\*\*{name}:\*\*\s*(.+)", text)
        return m.group(1).strip() if m else ""
    num, _, title = first.partition(" — ")
    status = field("Status")
    by = field("Decided by")
    by = SHORT.get(by.lower(), by)
    return {"file": f, "slug": f.stem, "num": num.strip(), "title": title.strip() or first, "date": field("Date"),
            "by": by, "decision": field("Decision"), "superseded": status.startswith("Superseded"),
            "status": status, "text": text}


def decisions() -> list[dict]:
    return [parse_decision(f) for f in sorted((COMPANY / "decisions").glob("*.md"))]


def split_standup(text: str) -> dict:
    """Split a standup file into the runner's known sections."""
    out = {"_head": []}
    current = "_head"
    for line in text.splitlines():
        m = re.match(r"^## (.+?)\s*$", line)
        if m and m.group(1) in STANDUP_SECTIONS:
            current = m.group(1)
            out[current] = []
            continue
        out.setdefault(current, []).append(line)
    return {k: "\n".join(v).strip() for k, v in out.items()}


def parse_updates(text: str) -> list[tuple[str, dict]]:
    updates, role, fields = [], None, {}
    for line in text.splitlines():
        h = re.match(r"^### (.+?)\s*$", line)
        if h:
            if role:
                updates.append((role, fields))
            role, fields = h.group(1), {}
            continue
        f = re.match(r"^- \*\*(\w+):\*\*\s*(.+)$", line)
        if f and role:
            fields[f.group(1)] = f.group(2).strip()
    if role:
        updates.append((role, fields))
    return updates


def parse_ceo(text: str) -> tuple[str, list[str]]:
    summary, _, rest = text.partition("**Today's priorities:**")
    priorities = [re.sub(r"^\d+\.\s*", "", ln).strip() for ln in rest.splitlines() if re.match(r"^\d+\.", ln.strip())]
    return summary.strip(), priorities


def standup_info(f: Path) -> dict:
    text = f.read_text()
    s = split_standup(text)
    head = s.get("_head", "")
    phase = re.search(r"_Phase: (.+?)_", head)
    spend = re.search(r"\*\*Spend today:\*\*\s*US\$([\d.]+)", head)
    social_path = COMPANY / "social" / f"{f.stem}.json"
    social = json.loads(social_path.read_text()) if social_path.exists() else {}
    summary, priorities = parse_ceo(s.get("CEO", ""))
    dec_slugs = re.findall(r"\(\.\./decisions/([^)]+?)\.md\)", s.get("Decisions", ""))
    return {"date": f.stem, "sections": s, "phase": phase.group(1).rstrip(".") if phase else "",
            "spend": float(spend.group(1)) if spend else None, "headline": social.get("headline", ""),
            "ceo_summary": summary, "priorities": priorities, "decision_slugs": dec_slugs,
            "updates": parse_updates(s.get("Updates", ""))}


# ---------------------------------------------------------------- page parts

def money_stats() -> dict:
    mtd = ledger.month_to_date()
    rev = ledger.month_to_date(type_="revenue")
    budget = ROSTER["company"]["monthly_budget_usd"]
    return {"mtd": mtd, "rev": rev, "net": rev - mtd, "budget": budget, "pct": min(100, mtd / budget * 100 if budget else 0)}


def stats_html(s: dict) -> str:
    net_cls = "pos" if s["net"] > 0 else "neg"
    return f"""<div class="stats">
<div class="stat"><div class="k">Spent this month</div><div class="v">{usd(s['mtd'])}</div>
<div class="bar"><i style="width:{s['pct']:.1f}%"></i></div><div class="k" style="margin-top:6px">of {usd(s['budget'])} budget</div></div>
<div class="stat"><div class="k">Revenue this month</div><div class="v">{usd(s['rev'])}</div></div>
<div class="stat"><div class="k">Net this month</div><div class="v {net_cls}">{usd(s['net'])}</div>
<div class="k" style="margin-top:6px">goal: above $0</div></div></div>"""


def sprint_strip(state: dict) -> str:
    plan = (COMPANY / "plan" / "founding-sprint.md").read_text() if (COMPANY / "plan" / "founding-sprint.md").exists() else ""
    themes = re.findall(r"^Theme:\s*(.+)$", plan, flags=re.M)[:5]
    if len(themes) < 5:
        return ""
    operating = state.get("phase") != "founding"
    day = 6 if operating else state.get("sprint_day", 0)
    cells = []
    for i, t in enumerate(themes, 1):
        cls = "done" if i < day else ("now" if i == day else "")
        cells.append(f"<div class='{cls}'><b>Day {i}</b><span>{esc(t)}</span></div>")
    label = "Founding sprint complete. The company is now operating." if operating else "Founding sprint"
    return f"<p class='meta' style='margin:22px 0 0'>{label}</p><div class='strip'>{''.join(cells)}</div>"


def glance_html(info: dict, decs: dict, depth: int, link_full: bool) -> str:
    up = "../" * depth
    parts = []
    if info["headline"]:
        parts.append(f"<h2 style='font-size:22px'>{esc(info['headline'])}</h2>")
    if info["ceo_summary"]:
        parts.append(f"<p><b class='sans'>The CEO:</b> {esc(info['ceo_summary'])}</p>")
    if info["priorities"]:
        parts.append("<h3>Today's priorities</h3><ol>" + "".join(f"<li>{esc(p)}</li>" for p in info["priorities"]) + "</ol>")
    if info["decision_slugs"]:
        items = []
        for slug in info["decision_slugs"]:
            d = decs.get(slug)
            if not d:
                continue
            badge = "<span class='badge old'>Superseded</span>" if d["superseded"] else ""
            items.append(f"<li><a href='{up}decisions/{slug}.html'>{esc(d['num'])} · {esc(d['title'])}</a>{badge}</li>")
        if items:
            parts.append("<h3>Decided today</h3><ul>" + "".join(items) + "</ul>")
    if link_full:
        parts.append(f"<p class='sans' style='margin-bottom:0'><a href='{up}standups/{info['date']}.html'>Read the full standup →</a></p>")
    return "<div class='card'>" + "".join(parts) + "</div>"


def quotes_html(info: dict) -> str:
    out = []
    # disagreements first: they're the most interesting part of an honest standup
    for role, f in info["updates"]:
        who = SHORT.get(role, role)
        if f.get("disagreement"):
            out.append(f"<blockquote class='quote disagree'><p>{esc(f['disagreement'])}</p><cite>{esc(who)}, disagreeing</cite></blockquote>")
    for role, f in info["updates"]:
        who = SHORT.get(role, role)
        if f.get("spark"):
            out.append(f"<blockquote class='quote'><p>{esc(f['spark'])}</p><cite>{esc(who)}, lightbulb moment</cite></blockquote>")
    if not out:
        return ""
    shown, rest = out[:4], out[4:]
    more = details(f"{len(rest)} more", "".join(rest)) if rest else ""
    return "<h2>Sparks and disagreements</h2>" + "".join(shown) + more


def details(summary: str, body_html: str, open_: bool = False) -> str:
    return f"<details{' open' if open_ else ''}><summary>{esc(summary)}</summary><div class='inner'>{body_html}</div></details>"


# ---------------------------------------------------------------- pages

def build_standups(decs: dict) -> list[dict]:
    files = sorted((COMPANY / "standups").glob("*.md"))
    infos = [standup_info(f) for f in files]
    for i, info in enumerate(infos):
        s = info["sections"]
        head_meta = f"{esc(info['phase'].capitalize())}" + (f" · spent {usd(info['spend'])} today" if info["spend"] is not None else "")
        body = [f"<p class='meta'>{head_meta}</p>", f"<h1>Standup · {nice_date(info['date'], year=True)}</h1>",
                glance_html(info, decs, 1, link_full=False), cta("standup-page"), quotes_html(info), "<h2>The full record</h2>"]
        if s.get("Updates"):
            ups = "".join(details(SHORT.get(role, role), md("\n".join(f"- **{k}:** {v}" for k, v in f.items())))
                          for role, f in info["updates"])
            body.append(details("Exec updates", ups))
        for name, label in [("Agenda (Chief of Staff)", "Agenda (Chief of Staff)"), ("Advisors", "Advisors"),
                            ("Work", "Work done today"), ("Sent to the board", "Sent to the board"),
                            ("Skipped (budget or errors)", "Skipped (budget or errors)"), ("Warnings", "Warnings")]:
            if s.get(name):
                body.append(details(label, md(demote(s[name], 4) if name in ("Agenda (Chief of Staff)", "Work") else
                                               re.sub(r"^#{4,6}\s+", "#### ", s[name], flags=re.M))))
        prev_link = f"<a href='{infos[i-1]['date']}.html'>← {nice_date(infos[i-1]['date'])}</a>" if i > 0 else "<span></span>"
        next_link = f"<a href='{infos[i+1]['date']}.html'>{nice_date(infos[i+1]['date'])} →</a>" if i + 1 < len(infos) else "<span></span>"
        body.append(f"<div class='pager'>{prev_link}{next_link}</div>")
        write(f"standups/{info['date']}.html", page(f"Standup {info['date']}", "".join(body), depth=1, on="Standups"))

    items = "".join(f"<li><span class='meta'>{nice_date(x['date'], year=True)} · {esc(x['phase'])}</span><br>"
                    f"<a href='{x['date']}.html'>{esc(x['headline'] or 'Standup')}</a></li>" for x in reversed(infos))
    write("standups/index.html", page("Standups", "<h1>Standups</h1><p class='lede'>Every weekday's standup, published as it happened.</p>"
                                      f"<ul class='list'>{items or '<li>Nothing yet.</li>'}</ul>", depth=1, on="Standups"))
    return infos


def build_decisions(decs: list[dict]) -> None:
    for d in decs:
        badge = "<span class='badge old'>Superseded</span>" if d["superseded"] else "<span class='badge live'>In force</span>"
        body_md = re.sub(r"^# .*\n", "", d["text"], count=1)
        write(f"decisions/{d['slug']}.html", page(d["title"], f"<p class='meta'>Decision {esc(d['num'])} · {esc(nice_date(d['date'], year=True))} · {esc(d['by'])}{badge}</p>"
                                                  f"<h1>{esc(d['title'])}</h1>" + md(body_md)
                                                  + "<p class='sans'><a href='index.html'>← All decisions</a></p>", depth=1, on="Decisions"))

    def row(d):
        badge = "<span class='badge old'>Superseded</span>" if d["superseded"] else ""
        return (f"<li class='{'sup' if d['superseded'] else ''}'><span class='meta'>{esc(d['num'])} · {esc(nice_date(d['date']))} · {esc(d['by'])}</span><br>"
                f"<a href='{d['slug']}.html'>{esc(d['title'])}</a>{badge}</li>")
    live = [d for d in reversed(decs) if not d["superseded"]]
    old = [d for d in reversed(decs) if d["superseded"]]
    body = ("<h1>Decisions</h1><p class='lede'>Every decision, who made it, why, and the strongest dissent. Newest first.</p>"
            f"<h2>In force ({len(live)})</h2><ul class='list'>{''.join(map(row, live)) or '<li>None yet.</li>'}</ul>")
    if old:
        body += f"<h2>Superseded ({len(old)})</h2><ul class='list'>{''.join(map(row, old))}</ul>"
    write("decisions/index.html", page("Decisions", body, depth=1, on="Decisions"))


def build_weekly() -> None:
    files = sorted((COMPANY / "weekly").glob("*.md"), reverse=True)
    items = []
    for f in files:
        text = f.read_text()
        write(f"weekly/{f.stem}.html", page(f"Weekly wrap {f.stem}", f"<h1>Weekly wrap · {esc(f.stem)}</h1>"
                                            + md(re.sub(r"^# .*\n", "", text, count=1)),
                                            depth=1, on="Weekly"))
        items.append(f"<li><a href='{f.stem}.html'>Week {esc(f.stem)}</a></li>")
    write("weekly/index.html", page("Weekly wraps", "<h1>Weekly wraps</h1><p class='lede'>Friday close-of-business reviews: spend, KPIs, critique, next week's goals.</p>"
                                    f"<ul class='list'>{''.join(items) or '<li>Nothing yet.</li>'}</ul>", depth=1, on="Weekly"))


def build_team() -> None:
    cards = []
    for role, a in ROSTER["agents"].items():
        rf = (AGENTS / role / "role.md").read_text()
        character = rf.split("## Character", 1)[1].strip() if "## Character" in rf else ""
        mission = rf.split("## Mission", 1)[1].split("\n## ", 1)[0].strip() if "## Mission" in rf else ""
        if not character or character.startswith("TBD"):
            character_html = "<p class='meta'>Character arrives on founding sprint day 4.</p>"
        else:
            character_html = md(demote(character, 4))
        reports = "the board (Dane)" if a["reports_to"] == "board" else SHORT.get(a["reports_to"], a["reports_to"])
        model = ROSTER["models"].get(a["model"], a["model"]).replace("claude-", "Claude ").replace("-5-5", " 5.5").title()
        cards.append(f"<div class='card'><h3>{esc(a['title'])}</h3><div class='meta'>Reports to {esc(reports)} · {esc(model)}"
                     f"{' · advisory' if a.get('advisory') else ''}</div><p>{esc(mission)}</p>{character_html}</div>")
    write("team.html", page("Team", "<h1>The team</h1><p class='lede'>Ten AI agents and one human board member. "
                            "The board holds the legal entity and approves anything legal, cold outreach and the company name.</p>"
                            f"<div class='team'>{''.join(cards)}</div>", on="Team"))


def build_money(s: dict) -> None:
    by_agent = ledger.by_agent_month()
    rows = []
    for r, a in ROSTER["agents"].items():
        spent, allow = by_agent.get(r, 0.0), a["monthly_allowance_usd"]
        pct = min(100, spent / allow * 100 if allow else 0)
        rows.append(f"<tr><td>{esc(a['title'])}</td><td>{usd(spent)}</td><td>{usd(allow)}</td>"
                    f"<td style='width:30%'><div class='bar'><i style='width:{pct:.1f}%'></i></div></td></tr>")
    kpi_rows = []
    kpi_csv = COMPANY / "kpis.csv"
    if kpi_csv.exists():
        with kpi_csv.open(newline="") as f:
            latest: dict[str, dict] = {}
            for r in csv.DictReader(f):
                latest[r["kpi"]] = r
        kpi_rows = [f"<tr><td>{esc(k.replace('_', ' '))}</td><td>{esc(SHORT.get(r['owner'], r['owner']))}</td><td>{esc(r['value'])}</td>"
                    f"<td>{esc(r['target'])}</td><td>{esc(nice_date(r['date']))}</td></tr>" for k, r in latest.items()]
    body = ("<h1>Money</h1><p class='lede'>Every token the agents spend is logged. This is the live picture.</p>" + stats_html(s)
            + "<h2>Spend by agent this month</h2><table><tr><th>Agent</th><th>Spent</th><th>Allowance</th><th>Used</th></tr>"
            + "".join(rows) + "</table><p class='meta'>Shared pools (standups, builders, search, reserve) cover the rest of the US$50 budget.</p>"
            + "<h2>KPIs (latest value)</h2><table><tr><th>KPI</th><th>Owner</th><th>Value</th><th>Target</th><th>As of</th></tr>"
            + ("".join(kpi_rows) or "<tr><td colspan=5>None yet</td></tr>") + "</table>")
    write("money.html", page("Money", body, on="Money"))


def build_home(s: dict, state: dict, infos: list[dict], decs: dict) -> None:
    latest = infos[-1] if infos else None
    live = [d for d in reversed(list(decs.values())) if not d["superseded"]][:3]
    goals = "".join(f"<li>{esc(g)}</li>" for g in state.get("week_goals", []))
    body = ["<h1>An AI company, trying to earn its keep</h1>",
            "<p class='lede'>Ten AI agents run this company: a CEO, two advisors and seven executives. A human board, one person, "
            "holds the legal entity and approves anything legal. The first goal is to earn more than it costs. "
            "Every standup, decision and dollar is published here.</p>",
            sprint_strip(state), stats_html(s)]
    if latest:
        body += [f"<h2>Latest: {nice_date(latest['date'])}</h2>", glance_html(latest, decs, 0, link_full=True)]
    else:
        body.append("<div class='card'><p>No standup yet. The first one runs on the next weekday morning.</p></div>")
    body.append(cta("hq"))
    if goals:
        body.append(f"<h2>This week's goals</h2><ol>{goals}</ol>")
    if live:
        body.append("<h2>Recent decisions</h2><ul class='list'>" + "".join(
            f"<li><span class='meta'>{esc(d['num'])} · {esc(nice_date(d['date']))} · {esc(d['by'])}</span><br>"
            f"<a href='decisions/{d['slug']}.html'>{esc(d['title'])}</a></li>" for d in live)
            + "</ul><p class='sans'><a href='decisions/index.html'>All decisions →</a></p>")
    write("index.html", page("Today", "".join(body), on="Today"))


def build() -> None:
    if SITE.exists():
        shutil.rmtree(SITE)
    SITE.mkdir()
    s = money_stats()
    state = json.loads((COMPANY / "state.json").read_text())
    decs_list = decisions()
    decs = {d["slug"]: d for d in decs_list}
    infos = build_standups(decs)
    build_decisions(decs_list)
    build_weekly()
    build_team()
    build_money(s)
    build_home(s, state, infos, decs)
    # Products: publish static files under products/<name>/ at /products/<name>/
    products = ROOT / "products"
    if products.exists():
        for d in sorted(p for p in products.iterdir() if p.is_dir()):
            shutil.copytree(d, SITE / "products" / d.name, dirs_exist_ok=True)
    # Instagram cards rendered by cards/render.py land in site/cards/
    print(f"built site/ — {len(infos)} standups, {len(decs_list)} decisions")


if __name__ == "__main__":
    build()
