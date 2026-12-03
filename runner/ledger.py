"""The money ledger: every token and dollar in or out, one CSV row each."""
from __future__ import annotations

import csv
from datetime import datetime, timezone

from . import config

LEDGER = config.COMPANY / "ledger.csv"
FIELDS = [
    "timestamp_utc", "type", "category", "agent", "model", "purpose",
    "input_tokens", "cache_write_tokens", "cache_read_tokens", "output_tokens",
    "web_searches", "usd", "note",
]


def cost_usd(model: str, usage: dict) -> float:
    p = config.PRICING.get(model)
    if p is None:
        raise ValueError(f"No pricing for model {model}; add it to runner/config.py")
    inp = usage.get("input_tokens", 0)
    cw = usage.get("cache_write_tokens", 0)
    cr = usage.get("cache_read_tokens", 0)
    out = usage.get("output_tokens", 0)
    if model.startswith("claude-haiku-5-5") and inp + cw + cr > config.HAIKU_LONG_THRESHOLD:
        p = config.HAIKU_LONG_PROMPT
    usd = (
        inp * p["in"]
        + cw * p["in"] * config.CACHE_WRITE_MULT
        + cr * p["cache_read"]
        + out * p["out"]
    ) / 1_000_000
    usd += usage.get("web_searches", 0) * config.WEB_SEARCH_USD
    return round(usd, 6)


def append(row: dict) -> None:
    row = {k: row.get(k, "") for k in FIELDS}
    row["timestamp_utc"] = row["timestamp_utc"] or datetime.now(timezone.utc).isoformat(timespec="seconds")
    new = not LEDGER.exists() or LEDGER.stat().st_size == 0
    with LEDGER.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        w.writerow(row)


def rows() -> list[dict]:
    if not LEDGER.exists():
        return []
    with LEDGER.open(newline="") as f:
        return list(csv.DictReader(f))


def _local_month(ts: str) -> str:
    dt = datetime.fromisoformat(ts)
    return dt.astimezone(config.TZ).strftime("%Y-%m")


def _local_day(ts: str) -> str:
    return datetime.fromisoformat(ts).astimezone(config.TZ).strftime("%Y-%m-%d")


def month_to_date(*, type_: str = "cost", agent: str | None = None, category: str | None = None) -> float:
    month = config.now().strftime("%Y-%m")
    total = 0.0
    for r in rows():
        if r["type"] != type_ or _local_month(r["timestamp_utc"]) != month:
            continue
        if agent is not None and r["agent"] != agent:
            continue
        if category is not None and r["category"] != category:
            continue
        total += float(r["usd"] or 0)
    return round(total, 4)


def spent_on(day: str) -> float:
    return round(sum(float(r["usd"] or 0) for r in rows()
                     if r["type"] == "cost" and _local_day(r["timestamp_utc"]) == day), 4)


def by_agent_month() -> dict[str, float]:
    month = config.now().strftime("%Y-%m")
    out: dict[str, float] = {}
    for r in rows():
        if r["type"] == "cost" and _local_month(r["timestamp_utc"]) == month:
            out[r["agent"]] = round(out.get(r["agent"], 0.0) + float(r["usd"] or 0), 4)
    return out
