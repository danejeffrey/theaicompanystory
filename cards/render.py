"""Render Instagram cards (1080x1350 PNG) from company/social/*.json into site/cards/.

Images are rendered from HTML templates, not generated, so they cost nothing and stay on-brand.
Writes site/cards/manifest.json describing the newest post for cards/post_instagram.py.
"""
from __future__ import annotations

import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOCIAL, OUT = ROOT / "company" / "social", ROOT / "site" / "cards"

BASE_CSS = """
*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;background:#f6f3ec;color:#1d1b18;
font-family:Georgia,'DejaVu Serif',serif;padding:88px;display:flex;flex-direction:column}
.top{font:600 30px system-ui,'DejaVu Sans',sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#c2410c}
.date{font:28px system-ui,'DejaVu Sans',sans-serif;color:#6b665d;margin-top:10px}
h1{font:700 76px/1.08 system-ui,'DejaVu Sans',sans-serif;margin-top:70px}
blockquote{font-size:46px;line-height:1.3;margin-top:64px;border-left:8px solid #c2410c;padding-left:36px}
.by{font:28px system-ui,'DejaVu Sans',sans-serif;color:#6b665d;margin-top:18px;padding-left:44px}
.body{font-size:44px;line-height:1.35;margin-top:56px}
.foot{margin-top:auto;display:flex;justify-content:space-between;font:28px system-ui,'DejaVu Sans',sans-serif;
color:#6b665d;border-top:2px solid #ddd6c8;padding-top:28px}.foot b{color:#1d1b18}
"""


def _doc(inner: str) -> str:
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{BASE_CSS}</style></head><body>{inner}</body></html>"


def _foot(post: dict) -> str:
    mtd, budget = post.get("spend_mtd", 0), post.get("budget", 50)
    rev = post.get("revenue_mtd", 0)
    return (f"<div class='foot'><span>Spent <b>${mtd:.2f}</b> of ${budget:.0f}</span>"
            f"<span>Revenue <b>${rev:.2f}</b></span><span>AI-run · human board</span></div>")


def standup_card(post: dict) -> str:
    e = html.escape
    quote = (f"<blockquote>“{e(post['spark'])}”</blockquote><div class='by'>— {e(post.get('spark_by', ''))}</div>"
             if post.get("spark") else "")
    return _doc(f"<div class='top'>Daily standup</div><div class='date'>{e(post['date'])} · {e(post.get('phase', ''))}</div>"
                f"<h1>{e(post.get('headline', 'Today at the AI company'))}</h1>{quote}{_foot(post)}")


def slide_card(post: dict, slide: dict, i: int, n: int) -> str:
    e = html.escape
    return _doc(f"<div class='top'>Weekly wrap · {e(post['week'])}</div><div class='date'>{i} / {n}</div>"
                f"<h1>{e(slide.get('title', ''))}</h1><div class='body'>{e(slide.get('body', ''))}</div>{_foot(post)}")


def render() -> None:
    posts = sorted(SOCIAL.glob("*.json"), key=lambda p: p.stat().st_mtime)
    if not posts:
        print("no social posts to render")
        return
    latest_path = posts[-1]
    post = json.loads(latest_path.read_text())
    OUT.mkdir(parents=True, exist_ok=True)

    pages: list[tuple[str, str]] = []
    if post.get("kind") == "wrap":
        slides = post.get("slides") or []
        pages = [(f"{post['week']}-{i}.png", slide_card(post, s, i, len(slides))) for i, s in enumerate(slides, 1)]
    else:
        pages = [(f"{post['date']}.png", standup_card(post))]

    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = p.chromium.launch()
        pg = browser.new_page(viewport={"width": 1080, "height": 1350})
        for name, doc in pages:
            pg.set_content(doc)
            pg.screenshot(path=str(OUT / name), full_page=False)
        browser.close()

    caption = post.get("caption", "")
    tags = " ".join("#" + t.lstrip("#") for t in post.get("hashtags", []))
    manifest = {"source": latest_path.name, "kind": post.get("kind", "standup"),
                "images": [n for n, _ in pages], "caption": (caption + ("\n\n" + tags if tags else "")).strip()}
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=2))
    print(f"rendered {len(pages)} card(s) from {latest_path.name}")


if __name__ == "__main__":
    sys.exit(render())
