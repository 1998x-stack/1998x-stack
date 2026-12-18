#!/usr/bin/env python3
"""Refresh public repository metadata; never fetch private repositories."""
import argparse
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from datetime import datetime, timezone

def collect(user):
    rows = {}
    page = 1
    while True:
        url = f"https://api.github.com/users/{user}/repos?" + urlencode(
            dict(type="owner", sort="full_name", direction="asc", per_page=100, page=page))
        headers = {"Accept": "application/vnd.github+json", "User-Agent": "public-portfolio-inventory"}
        if os.getenv("GITHUB_TOKEN"):
            headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
        with urlopen(Request(url, headers=headers), timeout=30) as response:
            batch = json.load(response)
        if not isinstance(batch, list):
            raise ValueError("Unexpected API response")
        for r in batch:
            if r["private"] or r["fork"] or r["owner"]["login"].lower() != user.lower():
                continue
            rows[r["id"]] = {k:r.get(k) for k in ("id","name","html_url","description","language","topics","created_at","pushed_at","archived","stargazers_count","forks_count","size","default_branch","has_pages")}
        if len(batch) < 100:
            break
        page += 1
    return sorted(rows.values(), key=lambda r:r["name"].casefold())

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--user", default="1998x-stack")
    p.add_argument("--output", type=Path, default=Path("catalog/repositories.json"))
    args = p.parse_args()
    rows = collect(args.user)
    if not rows:
        raise RuntimeError("Empty inventory; refusing to replace snapshot")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temp = args.output.with_suffix(".tmp")
    temp.write_text(json.dumps({"generated_at":datetime.now(timezone.utc).isoformat(),"count":len(rows),"repositories":rows}, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    temp.replace(args.output)
    print(f"Collected {len(rows)} public non-fork repositories")

if __name__ == "__main__":
    main()
