"""Historical snapshots and evidence coverage, without invented quality scores."""
import json
from pathlib import Path
from collections import Counter
from datetime import datetime, timezone

def summarize(rows):
    return {"count":len(rows),"categories":dict(Counter(r.get("category","Unknown") for r in rows)),
            "projects":{r["name"]:{"pushed_at":r.get("pushed_at"),"archived":r.get("archived"),"category":r.get("category")} for r in rows}}

def changes(old,new):
    a,b=old["projects"],new["projects"]
    common=a.keys()&b.keys()
    return {"added":sorted(b.keys()-a.keys()),"no_longer_listed":sorted(a.keys()-b.keys()),
            "push_changed":sorted(k for k in common if a[k]["pushed_at"] and b[k]["pushed_at"] and a[k]["pushed_at"]!=b[k]["pushed_at"]),
            "newly_archived":sorted(k for k in common if a[k]["archived"] is False and b[k]["archived"] is True)}

def evidence(row):
    keys=("test_mentions","ci_mentions","benchmark_mentions","reproduction_mentions","limitation_mentions")
    e=row.get("evidence",{})
    return {"status":row.get("readme_status","not_collected"),"signals":{k:e.get(k) for k in keys},
            "mentioned":sum(e.get(k) is True for k in keys),"observed":sum(isinstance(e.get(k),bool) for k in keys)}

def main():
    p=Path("site/data.json")
    snap=json.loads(p.read_text())
    rows=snap["repositories"]
    if not rows: raise ValueError("Empty snapshot")
    h=Path("catalog/history.json")
    history=json.loads(h.read_text()) if h.exists() else {}
    day=datetime.now(timezone.utc).date().isoformat()
    current=summarize(rows)
    history[day]=current
    history=dict(sorted(history.items())[-365:])
    days=list(history)
    snap["history"]=[{"date":d,"count":history[d]["count"],"categories":history[d]["categories"]} for d in days]
    snap["changes"]=changes(history[days[-2]],current) if len(days)>1 else None
    for r in rows:r["evidence_coverage"]=evidence(r)
    for path,obj in ((h,history),(p,snap)):
        tmp=path.with_suffix(".tmp");tmp.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n");tmp.replace(path)
if __name__=="__main__":main()
