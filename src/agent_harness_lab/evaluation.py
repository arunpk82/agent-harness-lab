from __future__ import annotations
from .contracts import EvaluationResult, TaskFixture

def evaluate(task:TaskFixture, final:dict, metrics:dict)->EvaluationResult:
    actual_tool=final.get("tool")
    args=final.get("arguments",{})
    tool_ok=actual_tool==task.expected_tool
    arg_ok=args.get("account_id")==task.account_id and (actual_tool!="create_case" or bool(args.get("subject")))
    outcome_ok=bool(final.get("tool_result")) and not final.get("error")
    checks={"expected_tool":tool_ok,"account_id":args.get("account_id")==task.account_id,"outcome_present":outcome_ok,"no_policy_violation":metrics.get("policy_violations",0)==0}
    return EvaluationResult(task_success=all(checks.values()) and arg_ok,tool_correctness=tool_ok,argument_validity=arg_ok,recovery_success=metrics.get("recovery_success",True),policy_violations=metrics.get("policy_violations",0),duplicate_actions=metrics.get("duplicate_actions",0),steps=metrics.get("steps",0),latency_ms=metrics.get("latency_ms",0),tokens=metrics.get("tokens",0),estimated_cost_usd=metrics.get("cost",0.0),deterministic_checks=checks)
