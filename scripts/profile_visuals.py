"""Generate a self-contained SVG from the public inventory or Atlas snapshot."""
import json, re
from collections import Counter
from pathlib import Path
from xml.sax.saxutils import escape

def render(counts, label):
    total=sum(counts.values())
    if not total: raise ValueError("Empty inventory")
    items=sorted(counts.items(),key=lambda x:(-x[1],x[0]))
    height=105+len(items)*35
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{height}" viewBox="0 0 960 {height}"><rect width="960" height="{height}" rx="12" fill="#101b2b"/><g font-family="Arial,sans-serif"><text x="25" y="30" fill="#80d5d0" font-size="13" letter-spacing="2">REPOSITORY INTELLIGENCE / DOMAIN DISTRIBUTION</text><text x="25" y="65" fill="#f0f6fc" font-size="25" font-weight="bold">{total} public repositories</text>']
    for i,(name,n) in enumerate(items):
        y=87+i*35
        parts.append(f'<text x="25" y="{y+15}" fill="#b2c8d8" font-size="14">{escape(name)}</text><rect x="300" y="{y}" width="540" height="18" rx="3" fill="#24384b"/><rect x="300" y="{y}" width="{540*n/total:.2f}" height="18" rx="3" fill="#65c9c5"/><text x="865" y="{y+15}" fill="#f0f6fc" font-size="14">{n}</text>')
    parts.append(f'<text x="25" y="{height-12}" fill="#a0b8cc" font-size="11">{escape(label)} | Categories are heuristic, not research quality scores.</text></g></svg>')
    return "".join(parts)

def main():
    p=Path("site/data.json")
    if p.exists():
        data=json.loads(p.read_text())
        counts=Counter(r.get("category") or "Unclassified" for r in data["repositories"])
        label="Atlas snapshot: "+str(data.get("generated_at","date unavailable"))
    else:
        counts=Counter();cat=None
        for line in Path("catalog/README.md").read_text().splitlines():
            if line.startswith("## "):cat=re.sub(r" \\(\\d+\\)$","",line[3:])
            if cat and re.match(r"^- \\[.+\\]\\(https://github.com/1998x-stack/",line):counts[cat]+=1
        label="Public inventory snapshot"
    Path("assets/repository-distribution.svg").write_text(render(counts,label),encoding="utf-8")
if __name__=="__main__":main()
