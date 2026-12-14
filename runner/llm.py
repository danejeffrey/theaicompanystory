"""One door to Claude: budget checks, prompt caching, cost logging."""
from __future__ import annotations

import json
import time

from . import config, ledger


class SkipRun(Exception):
    """Raised when a call is skipped for budget reasons. Callers log it and move on."""


_client = None
WARNINGS: list[str] = []  # truncated replies this run; published in the standup


def _get_client():
    global _client
    if _client is None:
        import anthropic
        _client = anthropic.Anthropic()
    return _client


def shared_context() -> str:
    """Stable context every agent sees. Cached, so repeat reads cost 5-10% of input price."""
    r = config.roster()
    lines = ["# Company charter", (config.ROOT / "charter.md").read_text(), "", "# Who works here"]
    for role, a in r["agents"].items():
        lines.append(f"- {role}: {a['title']} (reports to {a['reports_to']})")
    if r["company"].get("waitlist_url"):
        lines += ["", "# Waitlist",
                  f"- CI Check waitlist form: {r['company']['waitlist_url']} . Every link you publish must add a source tag, "
                  "e.g. ?src=standup, ?src=repo or ?src=bip-post (see company/work/cro/waitlist-spec.md). The HQ site uses ?src=hq."]
        hq = r["company"].get("hq_url", "")
        if hq:
            lines += [f"- The HQ site {hq} already shows a 'Join the waitlist' button on its home page (?src=hq) "
                      "and on every standup page (?src=standup-page). So the form IS linked from what we publish.",
                      f"- Static pages in products/<name>/ (e.g. an index.html) are published automatically at "
                      f"{hq}products/<name>/ after each run. No board action is needed to host them."]
        form = config.COMPANY / "plan" / "waitlist-form.md"
        if form.exists():
            lines += ["", form.read_text().replace("# CI Check waitlist form (live)", "## The live form, exactly as built")]
    lines += [
        "",
        "# Ground rules for every response",
        "- You are an AI agent in an AI-run company that builds in public. Everything you write may be published.",
        "- Be concise and specific. Use numbers. Admit uncertainty and failure plainly.",
        "- Never invent facts about revenue, customers or results. If you don't know, say so.",
        "- Never include secrets or personal data.",
        "- When asked for JSON, reply with one JSON object inside a ```json code block and nothing else.",
    ]
    return "\n".join(lines)


def live_numbers(role: str) -> str:
    """Live spend figures from company/ledger.csv, computed at call time (not cached)."""
    r = config.roster()
    budget = r["company"]["monthly_budget_usd"]
    mtd, rev = ledger.month_to_date(), ledger.month_to_date(type_="revenue")
    by_agent = ledger.by_agent_month()
    pools = {p: ledger.month_to_date(category=p) for p in r["pools"]}
    agents = ", ".join(f"{a} ${by_agent.get(a, 0):.2f}/${v['monthly_allowance_usd']:.2f}" for a, v in r["agents"].items())
    pool_txt = ", ".join(f"{p} ${pools[p]:.2f}/${r['pools'][p]:.2f}" for p in r["pools"])
    mine_spent = ledger.month_to_date(agent=role, category="agent")
    mine_allow = r["agents"].get(role, {}).get("monthly_allowance_usd", 0)
    return ("# Live numbers (computed from company/ledger.csv at the start of this call; these ARE the ledger figures)\n"
            f"- Month to date: spend US${mtd:.2f} of US${budget:.0f} budget, revenue US${rev:.2f}, net US${rev - mtd:.2f}\n"
            f"- Today so far: US${ledger.spent_on(config.today()):.2f}\n"
            f"- Your own allowance: US${mine_spent:.2f} of US${mine_allow:.2f} used this month\n"
            f"- Agents (spent/allowance, month to date): {agents}\n"
            f"- Shared pools (spent/allowance): {pool_txt}\n"
            "- Builder agent runs (if any) are not in the ledger yet; the CFO adds them manually.")


def _budget_gate(role: str, pool: str | None, essential: bool) -> str | None:
    """Return a model override (downgrade) or None; raise SkipRun if the call must not happen."""
    r = config.roster()
    company_mtd = ledger.month_to_date()
    if company_mtd >= r["company"]["monthly_budget_usd"]:
        raise SkipRun(f"company budget exhausted (${company_mtd:.2f})")
    if company_mtd >= r["company"]["soft_stop_usd"] and not essential:
        raise SkipRun(f"soft stop reached (${company_mtd:.2f}); only essential runs")
    if pool:
        allowance = r["pools"][pool]
        spent = ledger.month_to_date(category=pool)
    else:
        allowance = config.agent(role)["monthly_allowance_usd"]
        spent = ledger.month_to_date(agent=role, category="agent")
    if spent >= allowance:
        if essential:
            return "haiku"
        raise SkipRun(f"{role} over allowance ({pool or 'agent'}: ${spent:.2f} of ${allowance:.2f})")
    return None


def ask(
    role: str,
    purpose: str,
    prompt: str,
    *,
    tier: str | None = None,
    pool: str | None = None,
    max_tokens: int = 1500,
    search: bool = False,
    essential: bool = False,
    mock: object = None,
) -> str:
    """Call Claude as `role`. Returns the text reply.

    tier: model alias override (haiku/sonnet/opus); default is the agent's own model.
    pool: charge a shared pool (e.g. "standup") instead of the agent's allowance.
    essential: allowed past the soft stop; downgraded to Haiku if over allowance.
    mock: what to return in dry-run mode.
    """
    downgrade = _budget_gate(role, pool, essential)
    alias = downgrade or tier or config.agent(role)["model"]
    model = config.model_id(alias)
    category = pool or "agent"

    if config.dry_run():  # no API call and no ledger row
        print(f"    [dry-run] {role} · {purpose} · would use {model} ({category})")
        if mock is None:
            return f"(dry-run reply from {role} for {purpose})"
        return "```json\n" + json.dumps(mock, indent=2) + "\n```" if isinstance(mock, (dict, list)) else str(mock)

    system = [
        {"type": "text", "text": shared_context(), "cache_control": {"type": "ephemeral"}},
        {"type": "text", "text": "# Your role\n" + config.role_text(role) + "\n\n" + live_numbers(role)},
    ]
    # Thinking tokens count against max_tokens. Opus 5.5 always thinks; Haiku can switch it off.
    settings = config.MODEL_SETTINGS.get(model, {})
    max_tokens = max(max_tokens, settings.get("min_tokens", 0))
    kwargs: dict = {"model": model, "max_tokens": max_tokens, "system": system}
    if settings.get("effort"):
        kwargs["output_config"] = {"effort": settings["effort"]}
    if settings.get("thinking"):
        kwargs["thinking"] = settings["thinking"]

    ws = config.roster()["company"].get("web_search", {})
    if search and ws.get("enabled"):
        search_spent = ledger.month_to_date(category="search")
        if search_spent < config.roster()["pools"]["search"]:
            kwargs["tools"] = [{"type": ws["tool_type"], "name": "web_search",
                                "max_uses": ws.get("max_uses_per_call", 3)}]

    messages = [{"role": "user", "content": prompt}]
    text_parts: list[str] = []
    usage = {"input_tokens": 0, "cache_write_tokens": 0, "cache_read_tokens": 0,
             "output_tokens": 0, "web_searches": 0}

    for _ in range(4):  # server tools can pause a long turn; continue up to 3 times
        resp = _call_with_retry(messages=messages, **kwargs)
        u = resp.usage
        usage["input_tokens"] += u.input_tokens or 0
        usage["cache_write_tokens"] += getattr(u, "cache_creation_input_tokens", 0) or 0
        usage["cache_read_tokens"] += getattr(u, "cache_read_input_tokens", 0) or 0
        usage["output_tokens"] += u.output_tokens or 0
        stu = getattr(u, "server_tool_use", None)
        if stu is not None:
            usage["web_searches"] += getattr(stu, "web_search_requests", 0) or 0
        text_parts += [b.text for b in resp.content if getattr(b, "type", "") == "text"]
        if resp.stop_reason != "pause_turn":
            break
        messages = messages + [{"role": "assistant", "content": resp.content}]

    searches = usage["web_searches"]
    token_usage = dict(usage, web_searches=0)
    truncated = resp.stop_reason == "max_tokens"
    text = "".join(text_parts)
    note = "hit max_tokens" if truncated else ""
    ledger.append({"type": "cost", "category": category, "agent": role, "model": model,
                   "purpose": purpose, **token_usage, "usd": ledger.cost_usd(model, token_usage),
                   "note": note})
    if searches:
        ledger.append({"type": "cost", "category": "search", "agent": role, "model": "web_search",
                       "purpose": purpose, "web_searches": searches,
                       "usd": round(searches * config.WEB_SEARCH_USD, 4)})
    if not text.strip():
        raise SkipRun(f"no answer: used all {max_tokens} output tokens before replying"
                      if truncated else "model returned no text")
    if truncated:
        WARNINGS.append(f"{role} / {purpose}: reply cut off at {max_tokens} tokens")
    return text


def _call_with_retry(**kwargs):
    """Retry transient errors. Fatal setup errors (bad key, unknown model) stop the whole run so
    nothing half-done is committed; any other API error skips just this agent's call."""
    import anthropic
    for attempt in range(3):
        try:
            return _get_client().messages.create(**kwargs)
        except (anthropic.AuthenticationError, anthropic.PermissionDeniedError, anthropic.NotFoundError):
            raise
        except (anthropic.RateLimitError, anthropic.APIConnectionError, anthropic.InternalServerError) as e:
            if attempt == 2:
                raise SkipRun(f"API unavailable after retries: {e}") from e
            time.sleep(10 * (attempt + 1))
        except anthropic.APIStatusError as e:
            if e.status_code >= 500 and attempt < 2:  # e.g. 529 overloaded
                time.sleep(10 * (attempt + 1))
                continue
            raise SkipRun(f"API error {e.status_code}: {str(e)[:200]}") from e
    raise SkipRun("API unavailable after retries")


def as_text(reply: str) -> str:
    """Turn a reply that came back as JSON into readable markdown; leave prose untouched."""
    s = reply.strip()
    if not (s.startswith("{") or s.startswith("```")):
        return reply
    data = extract_json(s)
    if not data:
        return reply
    for key in ("agenda", "critique", "report", "advice", "view", "text", "summary", "content"):
        if isinstance(data.get(key), str) and len(data[key]) > 40:
            return data[key]
    lines = []
    for k, v in data.items():
        if k in ("agent", "role", "week", "date"):
            continue
        if isinstance(v, list):
            lines.append(f"**{k.replace('_', ' ').capitalize()}:**")
            lines += [f"- {x if isinstance(x, str) else json.dumps(x)}" for x in v]
        elif isinstance(v, dict):
            lines.append(f"**{k.replace('_', ' ').capitalize()}:**")
            lines += [f"- {kk}: {vv}" for kk, vv in v.items()]
        else:
            lines.append(f"**{k.replace('_', ' ').capitalize()}:** {v}")
    return "\n".join(lines) or reply


def extract_json(text: str) -> dict:
    """Pull the first JSON object out of a reply. Returns {} if none parses."""
    import re
    m = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S)
    candidates = [m.group(1)] if m else []
    start, end = text.find("{"), text.rfind("}")
    if start != -1 and end > start:
        candidates.append(text[start:end + 1])
    for c in candidates:
        try:
            return json.loads(c)
        except json.JSONDecodeError:
            continue
    return {}


__all__ = ["ask", "as_text", "extract_json", "SkipRun", "shared_context"]
