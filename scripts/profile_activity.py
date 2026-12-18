"""Generate profile panels from public Atlas metadata; never infer research outcomes."""
import json
from collections import Counter
from pathlib import Path
from xml.sax.saxutils import escape
from datetime import datetime, timezone

FEATURED=("Generative-UI","Agentic-Supply-Chain-Lab","ddz-rl-lab","pi-memory","Weight-Space-Programming","mini-vllm","qwen-swe-agent","math-html-lesson")
KEYS=("test_mentions","ci_mentions","benchmark_mentions","reproduction_mentions","limitation_mentions")
def recent(rows):
    return sorted((r for r in rows if r.get("pushed_at") and r["name"]!="1998x-stack" and not r.get("archived")),key=lambda r:(r["pushed_at"],r["name"]),reverse=True)[:6]
def panel(title, subtitle, lines):
    h=105+len(lines)*31
    body="".join(f'<text x="24" y="{87+i*31}" fill="#c2d8e8" font-size="15">{escape(line)}</text>' for i,line in enumerate(lines))
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{h}" viewBox="0 0 960 {h}"><rect width="960" height="{h}" rx="12" fill="#101b2b"/><g font-family="Arial,sans-serif"><text x="24" y="32" fill="#80d5d0" font-size="18" font-weight="bold">{escape(title)}</text><text x="24" y="55" fill="#a0b8cc" font-size="12">{escape(subtitle)}</text>{body}</g></svg>'
def generate(snap):
    rows=snap["repositories"]
    if not rows:raise ValueError("Empty inventory")
    if any(r.get("private") or r.get("fork") or r.get("html_url")!="https://github.com/1998x-stack/"+r["name"] for r in rows):raise ValueError("Unexpected repository")
    latest=recent(rows)
    date=str(snap.get("generated_at","date unavailable"))[:25]
    activity=Counter(r["pushed_at"][:7] for r in rows if r.get("pushed_at"))
    index={r["name"]:r for r in rows}
    evidence=[]
    for n in FEATURED:
        e=index.get(n,{}).get("evidence",{})
        states=["+" if e.get(k) is True else "-" if e.get(k) is False else "?" for k in KEYS]
        evidence.append(n+"   |   "+"   /   ".join(states))
    return {
      "recent-research.svg":panel("RECENT PROJECT ACTIVITY","Latest public push dates, not research outcomes | "+date,[r["pushed_at"][:10]+"   /   "+r["name"] for r in latest] or ["Push metadata not available"]),
      "development-activity.svg":panel("DEVELOPMENT ACTIVITY","Latest push month per repository; not commit frequency | "+date,[f"{m}   /   {n} repositories" for m,n in sorted(activity.items())[-12:]] or ["Push metadata not available"]),
      "engineering-evidence.svg":panel("ENGINEERING EVIDENCE","Tests / CI / Benchmark / Reproduction / Limitations | + mentioned, - not detected, ? unknown",evidence)
    }
def main():
    snap=json.loads(Path("site/data.json").read_text())
    for name,svg in generate(snap).items():Path("assets",name).write_text(svg,encoding="utf-8")
if __name__=="__main__":main()
