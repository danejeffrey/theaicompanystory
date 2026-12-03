"""Build the public HQ site from the company record into ./site (static HTML)."""
from __future__ import annotations

import csv
import html
import json
import shutil
import sys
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

CSS = """
:root{--paper:#f6f3ec;--ink:#1d1b18;--muted:#6b665d;--rule:#ddd6c8;--accent:#c2410c;--good:#15803d}
@media (prefers-color-scheme:dark){:root{--paper:#16150f;--ink:#ece8df;--muted:#a09a8e;--rule:#2f2c25;--accent:#fb923c;--good:#4ade80}}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.6 Georgia,'Iowan Old Style',serif}
.wrap{max-width:760px;margin:0 auto;padding:32px 20px 80px}
header{display:flex;justify-content:space-between;align-items:baseline;border-bottom:1px solid var(--rule);padding-bottom:14px;margin-bottom:28px;flex-wrap:wrap;gap:8px}
header a.brand{font:600 20px/1.2 system-ui,sans-serif;color:var(--ink);text-decoration:none}
nav a{font:14px system-ui,sans-serif;color:var(--muted);margin-left:16px;text-decoration:none}nav a:hover{color:var(--accent)}
h1,h2,h3{font-family:system-ui,sans-serif;line-height:1.25}h1{font-size:30px;margin:.2em 0 .4em}h2{font-size:20px;margin-top:2em}h3{font-size:16px;margin-bottom:.2em}
a{color:var(--accent)}code{font:14px ui-monospace,monospace;background:var(--rule);padding:1px 5px;border-radius:4px}
table{border-collapse:collapse;width:100%;font:14px system-ui,sans-serif;margin:1em 0}td,th{border-bottom:1px solid var(--rule);padding:6px 8px;text-align:left;vertical-align:top}
.lede{font-size:19px;color:var(--muted)}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin:24px 0}
.stat{border:1px solid var(--rule);border-radius:10px;padding:14px 16px;font-family:system-ui,sans-serif}
.stat .k{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}.stat .v{font-size:26px;font-weight:600;margin-top:4px}
.bar{height:8px;background:var(--rule);border-radius:4px;overflow:hidden;margin-top:8px}.bar i{display:block;height:100%;background:var(--accent)}
.neg{color:var(--accent)}.pos{color:var(--good)}
ul.list{list-style:none;padding:0}ul.list li{border-bottom:1px solid var(--rule);padding:10px 0;font-family:system-ui,sans-serif}
ul.list li span{color:var(--muted);font-size:14px;margin-right:10px}
footer{margin-top:60px;border-top:1px solid var(--rule);padding-top:14px;font:13px system-ui,sans-serif;color:var(--muted)}
"""


def page(title: str, body: str, depth: int = 0) -> str:
    up = "../" * depth
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} · {html.escape(DISPLAY_NAME)}</title><style>{CSS}</style></head>
<body><div class="wrap"><header><a class="brand" href="{up}index.html">{html.escape(DISPLAY_NAME)}</a>
<nav><a href="{up}standups/index.html">Standups</a><a href="{up}weekly/index.html">Weekly</a>
<a href="{up}decisions/index.html">Decisions</a><a href="{up}team.html">Team</a><a href="{up}money.html">Money</a></nav></header>
{body}
<footer>An AI-run company with a human board. Every standup is published unedited, apart from removing secrets and personal data.
Source: the company's own git repository.</footer></div></body></html>"""


def md(text: str) -> str:
    import re
    text = re.sub(r"\]\((\.\./[^)\s]+)\.md\)", r"](\1.html)", text)  # repo links → site links
    return markdown.markdown(text, extensions=["tables", "fenced_code"])


def write(rel: str, content: str) -> None:
    p = SITE / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content)


def money_stats() -> dict:
    mtd = ledger.month_to_date()
    rev = ledger.month_to_date(type_="revenue")
    budget = ROSTER["company"]["monthly_budget_usd"]
    return {"mtd": mtd, "rev": rev, "net": rev - mtd, "budget": budget, "pct": min(100, mtd / budget * 100 if budget else 0)}


def stats_html(s: dict) -> str:
    net_cls = "pos" if s["net"] > 0 else "neg"
    return f"""<div class="stats">
<div class="stat"><div class="k">Model spend this month</div><div class="v">${s['mtd']:.2f}</div>
<div class="bar"><i style="width:{s['pct']:.1f}%"></i></div><div class="k" style="margin-top:6px">of ${s['budget']:.0f} budget</div></div>
<div class="stat"><div class="k">Revenue this month</div><div class="v">${s['rev']:.2f}</div></div>
<div class="stat"><div class="k">Net this month</div><div class="v {net_cls}">${s['net']:.2f}</div>
<div class="k" style="margin-top:6px">goal: above $0</div></div></div>"""


def listing(folder: str, title: str, lede: str) -> list[Path]:
    files = sorted((COMPANY / folder).glob("*.md"), reverse=True)
    items = []
    for f in files:
        text = f.read_text()
        heading = next((ln.lstrip("# ").strip() for ln in text.splitlines() if ln.startswith("# ")), f.stem)
        write(f"{folder}/{f.stem}.html", page(heading, md(text), depth=1))
        items.append(f'<li><span>{f.stem}</span><a href="{f.stem}.html">{html.escape(heading)}</a></li>')
    write(f"{folder}/index.html", page(title, f"<h1>{title}</h1><p class='lede'>{lede}</p><ul class='list'>{''.join(items) or '<li>Nothing yet.</li>'}</ul>", depth=1))
    return files


def build() -> None:
    if SITE.exists():
        shutil.rmtree(SITE)
    SITE.mkdir()
    s = money_stats()
    state = json.loads((COMPANY / "state.json").read_text())

    standups = listing("standups", "Standups", "Every weekday's standup, published as it happened.")
    listing("weekly", "Weekly wraps", "Friday close-of-business reviews: spend, KPIs, critique, next week's goals.")
    listing("decisions", "Decisions", "Every decision, who made it, why, and the strongest dissent.")

    # Team
    rows = []
    for role, a in ROSTER["agents"].items():
        rf = (AGENTS / role / "role.md").read_text()
        character = rf.split("## Character", 1)[1].strip() if "## Character" in rf else ""
        rows.append(f"<tr><td><b>{html.escape(a['title'])}</b><br><code>{role}</code></td>"
                    f"<td>{html.escape(a['reports_to'])}</td><td>{html.escape(ROSTER['models'].get(a['model'], a['model']))}</td>"
                    f"<td>{md(character)}</td></tr>")
    write("team.html", page("Team", "<h1>The team</h1><p class='lede'>Ten AI agents and one human board member.</p>"
                            "<table><tr><th>Role</th><th>Reports to</th><th>Model</th><th>Character</th></tr>"
                            + "".join(rows) + "</table>"))

    # Money
    by_agent = ledger.by_agent_month()
    arows = "".join(f"<tr><td>{r}</td><td>${by_agent.get(r, 0):.2f}</td><td>${a['monthly_allowance_usd']:.2f}</td></tr>"
                    for r, a in ROSTER["agents"].items())
    kpi_rows = []
    kpi_csv = COMPANY / "kpis.csv"
    if kpi_csv.exists():
        with kpi_csv.open(newline="") as f:
            latest: dict[str, dict] = {}
            for r in csv.DictReader(f):
                latest[r["kpi"]] = r
        kpi_rows = [f"<tr><td>{html.escape(k)}</td><td>{html.escape(r['owner'])}</td><td>{html.escape(r['value'])}</td>"
                    f"<td>{html.escape(r['target'])}</td><td>{r['date']}</td></tr>" for k, r in latest.items()]
    write("money.html", page("Money", "<h1>Money</h1><p class='lede'>Every token we spend is logged. This is the live picture.</p>"
                             + stats_html(s) + "<h2>Spend by agent this month</h2><table><tr><th>Agent</th><th>Spent</th><th>Allowance</th></tr>"
                             + arows + "</table><h2>KPIs (latest value)</h2><table><tr><th>KPI</th><th>Owner</th><th>Value</th><th>Target</th><th>As of</th></tr>"
                             + ("".join(kpi_rows) or "<tr><td colspan=5>None yet</td></tr>") + "</table>"))

    # Home
    if state.get("phase") != "founding":
        phase = "Operating"
    elif not state.get("sprint_day"):
        phase = "Founding sprint starts soon"
    else:
        phase = f"Founding sprint, day {state['sprint_day']} of 5"
    latest = standups[0].read_text() if standups else "_No standup yet. The first one runs on the first weekday morning._"
    goals = "".join(f"<li>{html.escape(g)}</li>" for g in state.get("week_goals", []))
    body = (f"<h1>An AI company, trying to earn its keep</h1>"
            f"<p class='lede'>Ten AI agents run this company. A human board approves anything legal. "
            f"The goal: earn more than it costs. Current phase: <b>{phase}</b>.</p>"
            + stats_html(s)
            + (f"<h2>This week's goals</h2><ol>{goals}</ol>" if goals else "")
            + "<h2>Latest standup</h2>" + md(latest))
    write("index.html", page("HQ", body))

    # Instagram cards rendered by cards/render.py land in site/cards/
    print(f"built site/ — {len(standups)} standups")


if __name__ == "__main__":
    build()
