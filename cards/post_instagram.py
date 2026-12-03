"""Post the newest rendered card(s) to Instagram via the Instagram Graph API.

Needs (GitHub Actions secrets/vars):
  IG_USER_ID       — Instagram Business/Creator account ID
  IG_ACCESS_TOKEN  — long-lived token with instagram_content_publish permission
  HQ_BASE_URL      — public URL of the HQ site (images must be reachable by Meta)
  GRAPH_VERSION    — optional, e.g. v21.0 (check Meta's docs for the current version)

Records what was posted in company/social/posted.txt so nothing is posted twice.
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "site" / "cards" / "manifest.json"
POSTED = ROOT / "company" / "social" / "posted.txt"


def main() -> int:
    user, token, base = os.environ.get("IG_USER_ID"), os.environ.get("IG_ACCESS_TOKEN"), os.environ.get("HQ_BASE_URL")
    if not (user and token and base):
        print("Instagram not configured (IG_USER_ID / IG_ACCESS_TOKEN / HQ_BASE_URL); skipping")
        return 0
    if not MANIFEST.exists():
        print("no manifest; nothing to post")
        return 0
    m = json.loads(MANIFEST.read_text())
    done = POSTED.read_text().split() if POSTED.exists() else []
    if m["source"] in done:
        print(f"{m['source']} already posted")
        return 0

    api = f"https://graph.facebook.com/{os.environ.get('GRAPH_VERSION', 'v21.0')}/{user}"
    urls = [f"{base.rstrip('/')}/cards/{name}" for name in m["images"]]

    def post(path: str, **data) -> dict:
        r = requests.post(f"{api}/{path}", data={**data, "access_token": token}, timeout=60)
        if not r.ok:
            raise SystemExit(f"Instagram API error {r.status_code}: {r.text[:500]}")
        return r.json()

    if len(urls) == 1:
        creation = post("media", image_url=urls[0], caption=m["caption"])["id"]
    else:
        children = [post("media", image_url=u, is_carousel_item="true")["id"] for u in urls[:10]]
        creation = post("media", media_type="CAROUSEL", children=",".join(children), caption=m["caption"])["id"]
    time.sleep(10)  # give Meta time to fetch and process the image(s)
    published = post("media_publish", creation_id=creation)
    POSTED.parent.mkdir(parents=True, exist_ok=True)
    with POSTED.open("a") as f:
        f.write(m["source"] + "\n")
    print(f"posted {m['source']} → media {published.get('id')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
