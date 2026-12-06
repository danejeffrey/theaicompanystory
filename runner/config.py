"""Paths, roster loading and model pricing."""
from __future__ import annotations

import os
from datetime import datetime
from functools import lru_cache
from pathlib import Path
from zoneinfo import ZoneInfo

import yaml

ROOT = Path(__file__).resolve().parent.parent
COMPANY = ROOT / "company"
AGENTS = ROOT / "agents"
TZ = ZoneInfo("Australia/Sydney")

# USD per million tokens. Source: https://platform.claude.com/docs/en/about-claude/pricing
# (checked 2026-12-03). Update here if prices change.
PRICING = {
    "claude-haiku-5-5": {"in": 0.10, "out": 0.50, "cache_read": 0.01},
    "claude-sonnet-5-5": {"in": 2.00, "out": 10.00, "cache_read": 0.10},
    "claude-opus-5-5": {"in": 4.00, "out": 20.00, "cache_read": 0.20},
}
# Haiku 5.5 charges more when a prompt exceeds 100K tokens.
HAIKU_LONG_PROMPT = {"in": 0.50, "out": 2.50, "cache_read": 0.05}
HAIKU_LONG_THRESHOLD = 100_000
CACHE_WRITE_MULT = 1.25  # 5-minute cache TTL

# Per-model call settings. Thinking tokens count against max_tokens, so every model gets a
# floor high enough to think AND answer. Source: platform.claude.com/docs effort + extended thinking.
# - Opus 5.5 always thinks (thinking can't be disabled): big floor, medium effort.
# - Haiku 5.5 does routine work: thinking off (allowed at effort high or below), low effort.
# - Sonnet 5.5 does real work: medium effort (its default is high), generous floor.
MODEL_SETTINGS = {
    "claude-opus-5-5": {"effort": "medium", "min_tokens": 8000},
    "claude-sonnet-5-5": {"effort": "medium", "min_tokens": 4000},
    "claude-haiku-5-5": {"effort": "low", "thinking": {"type": "disabled"}, "min_tokens": 1500},
}
WEB_SEARCH_USD = 0.01


def now() -> datetime:
    return datetime.now(TZ)


def today() -> str:
    return now().strftime("%Y-%m-%d")


def dry_run() -> bool:
    """Dry run = no API calls, canned responses, zero cost. Default when no key is set."""
    return os.environ.get("COMPANY_DRY_RUN") == "1" or not os.environ.get("ANTHROPIC_API_KEY")


@lru_cache(maxsize=1)
def roster() -> dict:
    return yaml.safe_load((AGENTS / "roster.yaml").read_text())


def model_id(alias_or_id: str) -> str:
    return roster()["models"].get(alias_or_id, alias_or_id)


def agent(role: str) -> dict:
    return roster()["agents"][role]


def role_text(role: str) -> str:
    return (AGENTS / role / "role.md").read_text()
