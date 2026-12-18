"""Bounded README evidence extraction and related-project graph."""
import re, json, os, base64
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from collections import Counter
from math import log
from scripts.analyze import classify

def extract(text):
    return {
        "readme_present": True,
        "test_mentions": bool(re.search(r"\b(pytest|unittest|npm test|cargo test)\b",text,re.I)),
        "ci_mentions": bool(re.search(r"actions/(?:workflows|runs)/",text,re.I)),
        "benchmark_mentions": bool(re.search(r"benchmark|评测|基准",text,re.I)),
        "reproduction_mentions": bool(re.search(r"reproduc|复现",text,re.I)),
        "limitation_mentions": bool(re.search(r"not implemented|not production|limitations|尚未|待完成",text,re.I)),
    }

def related(rows, limit=5):
    docs={r["name"]:set(r.get("tags",[]))|{"topic:"+t for t in r.get("topics",[])} for r in rows}
    freq=Counter(t for ts in docs.values() for t in ts)
    weights={t:log((len(rows)+1)/(n+1))+1 for t,n in freq.items()}
    out={}
    for a,ta in docs.items():
        scores=[]
        for b,tb in docs.items():
            if a==b or not ta&tb: continue
            common=ta&tb
            score=sum(weights[t] for t in common)/sum(weights[t] for t in ta|tb)
            scores.append({"name":b,"score":round(score,4),"shared":sorted(common)})
        out[a]=sorted(scores,key=lambda x:(-x["score"],x["name"]))[:limit]
    return out

def readme(row):
    from urllib.parse import quote
    url="https://api.github.com/repos/1998x-stack/"+quote(row["name"],safe="")+"/readme"
    headers={"Accept":"application/vnd.github+json","User-Agent":"repository-atlas"}
    if os.getenv("GITHUB_TOKEN"): headers["Authorization"]="Bearer "+os.environ["GITHUB_TOKEN"]
    try:
        with urlopen(Request(url,headers=headers),timeout=20) as response:
            payload=json.load(response)
        if payload.get("encoding")!="base64": return None,"unsupported_encoding"
        return base64.b64decode(payload["content"]).decode("utf-8",errors="replace")[:40000],"ok"
    except HTTPError as e:
        if e.code==404:return None,"not_found"
        if e.code in (403,429):raise
        return None,"http_"+str(e.code)
    except (OSError,ValueError,KeyError):return None,"unavailable"

def main():
    path=Path("site/data.json")
    snap=json.loads(path.read_text())
    rows=snap["repositories"]
    cachepath=Path("catalog/readme-cache.json")
    cache=json.loads(cachepath.read_text()) if cachepath.exists() else {}
    budget=int(os.getenv("ATLAS_README_BUDGET","60"))
    for r in rows:
        name=r["name"]
        if r["html_url"]!="https://github.com/1998x-stack/"+name or r.get("private") or r.get("fork"):raise ValueError("Unexpected repository")
        cached=cache.get(name)
        if cached and cached.get("pushed_at")==r.get("pushed_at") and cached.get("status") in ("ok","not_found"):pass
        elif budget>0:
            body,status=readme(r);budget-=1
            cached={"pushed_at":r.get("pushed_at"),"status":status,"evidence":extract(body) if body is not None else {}}
            if body is not None:
                enriched=classify({**r,"description":(r.get("description") or "")+" "+body[:12000]})
                cached["tags"]=enriched["tags"]
            cache[name]=cached
        else:cached=None
        if cached:
            r["readme_status"]=cached["status"]
            r["evidence"]=cached["evidence"]
            r["tags"]=sorted(set(r.get("tags",[]))|set(cached.get("tags",[])))
    snap["relationships"]=related(rows)
    snap["evidence_note"]="README mentions only; not verified execution. Relationships are shared-tag similarity, not dependencies."
    cache={r["name"]:cache[r["name"]] for r in rows if r["name"] in cache}
    for p,obj in [(cachepath,cache),(path,snap)]:
        tmp=p.with_suffix(".tmp");tmp.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n");tmp.replace(p)
if __name__=="__main__":main()
