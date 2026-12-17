"""Reading and writing the company record (the repo is the company's memory)."""
from __future__ import annotations

import csv
import json
from pathlib import Path

from . import config

STATE = config.COMPANY / "state.json"

# Paths agents may write to. Everything else (runner/, .github/, charter.md,
# ledger.csv, other agents' folders) is off-limits to agent output.
# Decisions are NOT writable as files: they go through the "decisions" list so the runner numbers them.
WRITABLE_PREFIXES = ("company/work/", "company/plan/", "products/")
WRITABLE_FILES = ("company/backlog.md", "company/kpis.md")
FORBIDDEN = ("company/ledger.csv", "company/state.json")


def load_state() -> dict:
    return json.loads(STATE.read_text())


def save_state(state: dict) -> None:
    STATE.write_text(json.dumps(state, indent=2) + "\n")


def read(rel: str, limit: int | None = None) -> str:
    p = config.ROOT / rel
    if not p.exists():
        return ""
    text = p.read_text()
    return text if limit is None or len(text) <= limit else text[:limit] + "\n…(truncated)"


def write(rel: str, text: str) -> Path:
    p = config.ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    return p


def append(rel: str, text: str) -> None:
    p = config.ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a") as f:
        f.write(text)


def may_write(role: str, rel: str) -> bool:
    rel = rel.lstrip("/")
    if ".." in Path(rel).parts or rel in FORBIDDEN:
        return False
    if rel == f"agents/{role}/role.md":  # an agent may edit its own role file (character section)
        return True
    return rel.startswith(WRITABLE_PREFIXES) or rel in WRITABLE_FILES


def latest_standup(before: str | None = None) -> tuple[str, str]:
    files = sorted((config.COMPANY / "standups").glob("*.md"))
    if before:
        files = [f for f in files if f.stem < before]
    if not files:
        return "", ""
    return files[-1].stem, files[-1].read_text()


def sprint_day_plan(day: int) -> str:
    """The '## Day N' section of the founding sprint plan."""
    text = read("company/plan/founding-sprint.md")
    marker = f"## Day {day}"
    if marker not in text:
        return ""
    section = text.split(marker, 1)[1]
    return (marker + section.split("\n## ", 1)[0]).strip()


TEXT_SUFFIXES = {".md", ".html", ".csv", ".json", ".txt", ".yml", ".yaml", ".css", ".js", ".py"}
PATH_RE = None


def file_index() -> str:
    """Every readable file in the record, so agents can name exactly what they need."""
    roots = [config.COMPANY / "work", config.COMPANY / "plan", config.COMPANY / "decisions",
             config.ROOT / "products", config.AGENTS]
    lines = []
    for root in roots:
        for p in sorted(root.rglob("*")):
            if p.is_file() and p.suffix in TEXT_SUFFIXES and p.name != "log.md":
                lines.append(f"- {p.relative_to(config.ROOT).as_posix()} ({p.stat().st_size // 1000 or 1} KB)")
    standups = sorted((config.COMPANY / "standups").glob("*.md"))[-5:]
    lines += [f"- {p.relative_to(config.ROOT).as_posix()}" for p in standups]
    lines += ["- company/kpis.md", "- company/backlog.md", "- charter.md"]
    return "\n".join(lines)


def named_files(text: str, max_files: int = 6, max_chars_each: int = 8000, max_total: int = 24000) -> str:
    """Full text of record files named in `text` (e.g. an assignment), so 'it wasn't in my inputs' can't happen."""
    import re
    global PATH_RE
    PATH_RE = PATH_RE or re.compile(r"(?:company|products|agents)/[\w./-]+\.\w+|charter\.md")
    seen, out, total = [], [], 0
    for m in PATH_RE.findall(text or ""):
        rel = m.rstrip(".,;:)")
        if rel in seen or ".." in rel:
            continue
        seen.append(rel)
        p = config.ROOT / rel
        if not p.is_file() or rel.endswith("ledger.csv"):
            out.append(f"### {rel}\n(not found in the record)")
            continue
        body = p.read_text(errors="replace")
        if len(body) > max_chars_each:
            body = body[:max_chars_each] + "\n…(truncated)"
        if total + len(body) > max_total:
            out.append(f"### {rel}\n(skipped: input limit reached; name fewer files)")
            continue
        out.append(f"### {rel}\n{body}")
        total += len(body)
        if len(seen) >= max_files:
            break
    return "\n\n".join(out)


def work_digest(max_chars_each: int = 1500, max_total: int = 14000) -> str:
    """Everyone's current work products, truncated — so agents can build on each other."""
    out, total = [], 0
    files = (sorted((config.COMPANY / "work").glob("*/*.md")) + sorted((config.COMPANY / "plan").glob("*.md"))
             + sorted(p for p in (config.ROOT / "products").rglob("*.md") if p.name != "README.md" or p.parent.name != "products"))
    for p in files:
        if p.name == "log.md":
            continue
        rel = p.relative_to(config.ROOT).as_posix()
        body = p.read_text()
        body = body if len(body) <= max_chars_each else body[:max_chars_each] + "\n…(truncated)"
        chunk = f"### {rel}\n{body}\n"
        if total + len(chunk) > max_total:
            out.append("…(more work files not shown)")
            break
        out.append(chunk)
        total += len(chunk)
    return "\n".join(out) or "(no work files yet)"


def recent_decisions(n: int = 5) -> str:
    """The last n decisions. Superseded ones are shown as one line so nobody works to them."""
    out = []
    for f in sorted((config.COMPANY / "decisions").glob("*.md"))[-n:]:
        text = f.read_text().strip()
        status = next((ln for ln in text.splitlines() if "**Status:** Superseded" in ln), "")
        out.append(f"{text.splitlines()[0]} — SUPERSEDED, do not follow ({status.split('**Status:**')[1].strip()})"
                   if status else text)
    return "\n\n".join(out) or "(none)"


def mark_superseded(number, by_rel: str) -> bool:
    """Append a Superseded status to decision `number`. Returns False if it doesn't exist."""
    try:
        n = int(str(number).lstrip("#").split("-")[0])
    except ValueError:
        return False
    matches = sorted((config.COMPANY / "decisions").glob(f"{n:04d}-*.md"))
    if not matches:
        return False
    by = Path(by_rel).stem[:4]
    for f in matches:  # duplicates from before numbering was fixed share a number; mark them all
        text = f.read_text()
        if "**Status:** Superseded" not in text:
            f.write_text(text.rstrip("\n") + f"\n- **Status:** Superseded by {by} on {config.today()}\n")
    return True


def next_decision_number() -> int:
    nums = [int(f.name[:4]) for f in (config.COMPANY / "decisions").glob("[0-9][0-9][0-9][0-9]-*.md")]
    return max(nums, default=0) + 1


def slug(text: str, n: int = 50) -> str:
    import re
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:n].rstrip("-") or "untitled"


def write_decision(d: dict, by: str) -> str:
    num = next_decision_number()
    import re
    # Strip any number the agent put in the title ("0002 — Foo", "Decision 3: Foo"); the runner numbers decisions.
    title = re.sub(r"^\s*(decision\s*)?#?\d+\s*[-—:.)]*\s*", "", str(d.get("title") or ""), flags=re.I) or "Untitled decision"
    rel = f"company/decisions/{num:04d}-{slug(title)}.md"
    write(rel, (
        f"# {num:04d} — {title}\n\n"
        f"- **Date:** {config.today()}\n"
        f"- **Decided by:** {by}\n"
        f"- **Decision:** {d.get('decision', '')}\n"
        f"- **Rationale:** {d.get('rationale', '')}\n"
        f"- **Dissent:** {d.get('dissent') or 'None recorded'}\n"
    ))
    replaced = [str(s) for s in (d.get("supersedes") or []) if mark_superseded(s, rel)]
    if replaced:
        append(rel, "- **Supersedes:** " + ", ".join(f"{int(str(s).lstrip('#').split('-')[0]):04d}" for s in replaced) + "\n")
    return rel


def append_kpi(kpi: str, owner: str, value, target="", unit="", note="") -> None:
    p = config.COMPANY / "kpis.csv"
    with p.open("a", newline="") as f:
        csv.writer(f).writerow([config.today(), kpi, owner, value, target, unit, note])
