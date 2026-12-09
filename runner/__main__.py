"""CLI: python -m runner daily | wrap | spend

Without ANTHROPIC_API_KEY (or with COMPANY_DRY_RUN=1) everything runs as a free dry run.
"""
from __future__ import annotations

import argparse
import json

from . import config, ledger, steps


def main() -> None:
    p = argparse.ArgumentParser(prog="runner")
    sub = p.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("daily", help="prep → standup → CEO → work → publish")
    d.add_argument("--force", action="store_true", help="rerun even if today's standup exists")
    w = sub.add_parser("wrap", help="Friday weekly wrap")
    w.add_argument("--force", action="store_true", help="rerun even if this week's wrap exists")
    sub.add_parser("spend", help="print month-to-date spend by agent")
    sub.add_parser("smoke", help="live check: key, all three models, JSON replies, web search (~US$0.05)")
    sub.add_parser("characters", help="one-off: agents with a TBD Character section write theirs")
    args = p.parse_args()

    if args.cmd == "smoke":
        smoke()
        return
    if args.cmd == "characters":
        characters()
        return

    if config.dry_run():
        print("DRY RUN: no API calls, canned replies, zero cost")
    if args.cmd == "daily":
        steps.run_daily(force=args.force)
    elif args.cmd == "wrap":
        steps.run_wrap(force=args.force)
    elif args.cmd == "spend":
        r = config.roster()
        for role, usd in sorted(ledger.by_agent_month().items()):
            allowance = r["agents"].get(role, {}).get("monthly_allowance_usd", "-")
            print(f"{role:16} US${usd:8.4f}   allowance {allowance}")
        print(f"{'TOTAL':16} US${ledger.month_to_date():8.4f}   budget {r['company']['monthly_budget_usd']}")


def smoke() -> None:
    """One tiny call per model tier against the real API. Fails loudly if anything is wrong."""
    from .llm import ask, extract_json
    if config.dry_run():
        raise SystemExit("smoke needs ANTHROPIC_API_KEY (and COMPANY_DRY_RUN unset)")
    before = len(ledger.rows())
    checks = [
        ("chief-of-staff", "haiku", False, 'Reply with JSON {"ok": true, "role": "<your role title>"}'),
        ("cto", "sonnet", True, 'Search the web once for "Claude API pricing" and reply with JSON '
                                '{"ok": true, "found": "<one fact you found>"}'),
        ("ceo", "opus", False, 'Reply with JSON {"ok": true, "first_priority": "<what you would focus on in week one, 10 words>"}'),
    ]
    failed = False
    for role, tier, search, prompt in checks:
        reply = ask(role, "smoke-test", prompt, tier=tier, search=search, max_tokens=400)
        data = extract_json(reply)
        status = "OK " if data.get("ok") else "BAD"
        failed |= not data.get("ok")
        print(f"{status} {role:15} {config.model_id(tier):20} {json.dumps(data)[:160]}")
    for r in ledger.rows()[before:]:
        print(f"    {r['agent']:15} {r['model']:20} in={r['input_tokens'] or 0:>6} cache_w={r['cache_write_tokens'] or 0:>6} "
              f"cache_r={r['cache_read_tokens'] or 0:>6} out={r['output_tokens'] or 0:>5} searches={r['web_searches'] or 0} US${float(r['usd']):.4f}")
    print(f"smoke total US${sum(float(r['usd']) for r in ledger.rows()[before:]):.4f}")
    if failed:
        raise SystemExit("smoke test failed")


def characters() -> None:
    """Let agents that never get a work block (CEO, advisors) write their Character section."""
    from .llm import SkipRun, ask, extract_json
    agents_dir = config.AGENTS
    def section(role):
        text = (agents_dir / role / "role.md").read_text()
        return text, text.split("## Character", 1)[1].strip() if "## Character" in text else ""
    peers = "\n\n".join(f"### {r}\n{section(r)[1]}" for r in config.roster()["agents"]
                         if section(r)[1] and not section(r)[1].startswith("TBD"))
    for role in config.roster()["agents"]:
        text, current = section(role)
        if current and not current.startswith("TBD"):
            continue
        prompt = (f"Founding sprint day 4: every agent writes their own Character section. You are {role}.\n\n"
                  f"## Characters your colleagues already wrote (be distinct from them)\n{peers}\n\n"
                  "Write yours in the same format. Reply with JSON: "
                  '{"name": "a name, with your role in brackets", "bio": "max 60 words, honest, specific to how you work", '
                  '"voice": "max 40 words: how you write and argue"}')
        try:
            c = extract_json(ask(role, "character", prompt, max_tokens=800,
                                 mock={"name": f"Dry Run ({role})", "bio": "Dry-run bio.", "voice": "Dry-run voice."}))
        except SkipRun as e:
            print(f"skipped {role}: {e}")
            continue
        if not c.get("name"):
            print(f"{role}: no usable reply")
            continue
        new = (f"## Character\n**Name:** {c['name']}\n\n**Bio:** {c.get('bio', '')}\n\n**Voice:** {c.get('voice', '')}\n")
        (agents_dir / role / "role.md").write_text(text.split("## Character", 1)[0] + new)
        print(f"{role}: {c['name']}")


if __name__ == "__main__":
    main()
