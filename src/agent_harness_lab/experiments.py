from __future__ import annotations
from collections import defaultdict
import statistics
from .contracts import TaskFixture, RunConfig
from .harness import Harness

def run_matrix(h:Harness,tasks:list[TaskFixture],configs:list[RunConfig],repeats:int=1):
    rows=[]
    for cfg in configs:
      for t in tasks:
       for r in range(repeats):
        x=h.run(t,cfg); rows.append({"run_id":x.run_id,"task":t.id,"approach":cfg.approach,"success":x.evaluation.task_success,"latency_ms":x.evaluation.latency_ms,"tokens":x.evaluation.tokens,"cost":x.evaluation.estimated_cost_usd,"status":x.status.value})
    return rows

def summarize(rows):
    groups=defaultdict(list)
    for r in rows: groups[r["approach"]].append(r)
    out={}
    for k,v in groups.items():
      lat=[x["latency_ms"] for x in v]; toks=[x["tokens"] for x in v]; out[k]={"runs":len(v),"success_rate":sum(x["success"] for x in v)/len(v),"mean_latency_ms":statistics.mean(lat),"stdev_latency_ms":statistics.pstdev(lat),"mean_tokens":statistics.mean(toks),"stdev_tokens":statistics.pstdev(toks),"mean_cost_usd":statistics.mean([x["cost"] for x in v])}
    return out
