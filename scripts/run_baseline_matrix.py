from pathlib import Path
import json
from agent_harness_lab.tasks import load_tasks
from agent_harness_lab.contracts import RunConfig
from agent_harness_lab.harness import Harness
from agent_harness_lab.experiments import run_matrix, summarize
ROOT=Path(__file__).resolve().parents[1]
tasks=load_tasks(ROOT/'data/tasks/tasks.json')
h=Harness(ROOT/'evidence')
rows=run_matrix(h,tasks,[RunConfig(approach='fixed'),RunConfig(approach='single_agent')],repeats=3)
out={'kind':'mock_baseline','repeats':3,'tasks':len(tasks),'rows':rows,'summary':summarize(rows)}
(ROOT/'evidence/baseline_matrix.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out['summary'],indent=2))
