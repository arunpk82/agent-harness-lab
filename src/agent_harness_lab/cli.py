from __future__ import annotations
import argparse, json
from pathlib import Path
from .tasks import load_tasks
from .contracts import RunConfig,FailureInjection
from .harness import Harness

def main():
 p=argparse.ArgumentParser(); p.add_argument("--task",default="T01"); p.add_argument("--approach",default="single_agent"); p.add_argument("--timeout",action="store_true"); p.add_argument("--malformed",action="store_true"); p.add_argument("--duplicate",action="store_true"); p.add_argument("--approval",action="store_true"); p.add_argument("--memory",action="store_true"); a=p.parse_args()
 root=Path(__file__).resolve().parents[2]; tasks=load_tasks(root/"data/tasks/tasks.json"); t=next(x for x in tasks if x.id==a.task)
 cfg=RunConfig(approach=a.approach,failures=FailureInjection(tool_timeout_once=a.timeout,malformed_args_once=a.malformed,duplicate_action_once=a.duplicate),require_approval_for_side_effects=a.approval,memory_enabled=a.memory)
 r=Harness(root/"evidence").run(t,cfg); print(r.model_dump_json(indent=2))
if __name__=="__main__": main()
