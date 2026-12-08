"""The board queue: GitHub issues labelled `board-approval`, answered by Dane."""
from __future__ import annotations

import json
import shutil
import subprocess

from . import config, record

LABEL = "board-approval"


def _gh_available() -> bool:
    return shutil.which("gh") is not None and not config.dry_run()


def _gh(*args: str) -> str:
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True).stdout


def items(limit: int = 15) -> list[dict]:
    """Recent board items with state and the board's latest comment."""
    if not _gh_available():
        return []
    try:
        raw = _gh("issue", "list", "--label", LABEL, "--state", "all", "--limit", str(limit),
                  "--json", "number,title,state,comments,updatedAt")
    except subprocess.CalledProcessError:
        return []
    out = []
    for it in json.loads(raw):
        comments = it.get("comments") or []
        out.append({
            "number": it["number"], "title": it["title"], "state": it["state"],
            "latest_comment": (comments[-1]["body"][:400] if comments else ""),
        })
    return out


def summary() -> str:
    its = items()
    if not its:
        return "(no board items, or board queue unavailable in this run)"
    return "\n".join(
        f"- #{i['number']} [{i['state']}] {i['title']}" + (f" — board said: {i['latest_comment']}" if i["latest_comment"] else "")
        for i in its
    )


def comment(number, body: str, by: str) -> str:
    """Add to an existing board item instead of opening a duplicate."""
    n = str(number).lstrip("#")
    full = f"Update from **{by}** on {config.today()}:\n\n{body}"
    if not _gh_available():
        record.append("company/board-queue-local.md", f"\n## Update to #{n}\n{full}\n")
        return f"(update queued locally for #{n})"
    try:
        _gh("issue", "comment", n, "--body", full)
    except subprocess.CalledProcessError:
        return request(f"Update to #{n}", body, by)  # issue missing: fall back to a new item
    return f"comment on #{n}"


def request(title: str, body: str, by: str) -> str:
    """Open a board-approval issue. Returns a reference string for the record."""
    full_body = f"Raised by **{by}** on {config.today()}.\n\n{body}\n\n---\nReply with approve / decline (and any conditions), then close the issue."
    if not _gh_available():
        record.append("company/board-queue-local.md", f"\n## {title}\n{full_body}\n")
        return f"(queued locally: {title})"
    _gh("label", "create", LABEL, "--color", "B60205", "--force",
        "--description", "Needs a decision from the human board")
    url = _gh("issue", "create", "--label", LABEL, "--title", f"[{by}] {title}", "--body", full_body).strip()
    return url
