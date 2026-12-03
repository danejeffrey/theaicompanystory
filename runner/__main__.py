"""CLI: python -m runner daily | wrap | spend

Without ANTHROPIC_API_KEY (or with COMPANY_DRY_RUN=1) everything runs as a free dry run.
"""
from __future__ import annotations

import argparse

from . import config, ledger, steps


def main() -> None:
    p = argparse.ArgumentParser(prog="runner")
    sub = p.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("daily", help="prep → standup → CEO → work → publish")
    d.add_argument("--force", action="store_true", help="rerun even if today's standup exists")
    sub.add_parser("wrap", help="Friday weekly wrap")
    sub.add_parser("spend", help="print month-to-date spend by agent")
    args = p.parse_args()

    if config.dry_run():
        print("DRY RUN: no API calls, canned replies, zero cost")
    if args.cmd == "daily":
        steps.run_daily(force=args.force)
    elif args.cmd == "wrap":
        steps.run_wrap()
    elif args.cmd == "spend":
        r = config.roster()
        for role, usd in sorted(ledger.by_agent_month().items()):
            allowance = r["agents"].get(role, {}).get("monthly_allowance_usd", "-")
            print(f"{role:16} US${usd:8.4f}   allowance {allowance}")
        print(f"{'TOTAL':16} US${ledger.month_to_date():8.4f}   budget {r['company']['monthly_budget_usd']}")


if __name__ == "__main__":
    main()
