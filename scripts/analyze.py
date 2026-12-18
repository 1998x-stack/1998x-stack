"""Deterministic multi-signal classification; not a semantic or originality audit."""
import json, re
from pathlib import Path
from collections import Counter
RULES = {
 "Agent systems": r"agent|harness|skill|opencode|claude|memory",
 "Retrieval & knowledge": r"rag|retrieval|search|wiki|ontology|knowledge|embedding",
 "Model systems": r"llm|gpt|bert|transformer|vllm|pytorch|cuda|lora|moe|qwen|weight.space|inference",
 "RL & simulation": r"reinforcement|\brl\b|dqn|ppo|mujoco|gym|mcts|game|robot|ddz|simulation",
 "Math & optimization": r"math|algebra|calculus|numerical|optimization|statistics|geometry|probability",
 "Data & economics": r"finance|economic|stock|investment|supply.chain|tjnj|shanghai|quant",
 "Systems engineering": r"linux|redis|sqlite|network|compiler|backend|http|distributed|rust|algorithm",
 "Media & visualization": r"video|audio|visual|svg|posts|blog|news|editor|youtube|ppt|generative.ui",
 "Education & tutorials": r"tutorial|learn|course|notes|education|teaching",
}
def classify(row):
    fields = [str(row.get("name") or "").replace("_","-"), str(row.get("description") or ""), " ".join(row.get("topics") or [])]
    scores = {k:sum(w for f,w in zip(fields,(3,2,2)) if re.search(p,f,re.I)) for k,p in RULES.items()}
    tags = sorted((k for k,v in scores.items() if v),key=lambda k:(-scores[k],k))
    return {**row,"category":tags[0] if tags else "Other / unclassified","tags":tags,"classification_method":"metadata-rules","classification_scores":{k:scores[k] for k in tags}}
def build(snapshot):
    rows=snapshot["repositories"]
    if not rows: raise ValueError("Empty snapshot")
    seen=set()
    result=[]
    for r in rows:
        name=r["name"]
        if not re.fullmatch(r"[A-Za-z0-9_.-]+",name) or r["html_url"] != "https://github.com/1998x-stack/"+name or r.get("private") or r.get("fork"):
            raise ValueError("Unexpected repository")
        if name.casefold() in seen: raise ValueError("Duplicate repository")
        seen.add(name.casefold())
        result.append(classify(r))
    return {"generated_at":snapshot["generated_at"],"source":"Public non-fork GitHub metadata; rule-based classification","repositories":result,"category_counts":dict(Counter(r["category"] for r in result))}
if __name__=="__main__":
    data=build(json.loads(Path("catalog/repositories.json").read_text()))
    Path("site/data.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
