from __future__ import annotations
import json, time, uuid
from pathlib import Path
from pydantic import ValidationError
from .contracts import *
from .environment import SyntheticEnvironment, state_hash
from .tools import ToolRegistry, ToolTimeout, ToolError
from .models import DeterministicMockModel, OpenAICompatibleModel
from .memory import LocalMemory
from .trace import TraceRecorder
from .evaluation import evaluate

class Harness:
    def __init__(self, evidence_dir:Path|str="evidence", memory=None):
        self.evidence_dir=Path(evidence_dir); self.evidence_dir.mkdir(parents=True,exist_ok=True); self.memory=memory or LocalMemory()
    def _model(self,label): return OpenAICompatibleModel() if label.startswith("live:") else DeterministicMockModel()
    def run(self, task:TaskFixture, config:RunConfig)->RunResult:
        rid=str(uuid.uuid4()); env=SyntheticEnvironment(); env.reset(); initial_hash=state_hash(env.state)
        trace=TraceRecorder(rid,self.evidence_dir/f"{rid}.jsonl"); state=RunState.CREATED; start=time.perf_counter(); metrics={"steps":0,"tokens":0,"cost":0.0,"policy_violations":0,"duplicate_actions":0,"recovery_success":True}
        trace.emit(EventType.RUN_STARTED,RunState.PREPARED,task_id=task.id,task_version=task.version,config=config.model_dump(),initial_state_hash=initial_hash)
        model=self._model(config.model); tools=ToolRegistry(env); state=RunState.RUNNING; final={}
        namespace=f"task:{task.id}"
        if config.memory_enabled:
            mem=self.memory.read_context(namespace); trace.emit(EventType.MEMORY_READ,state,count=len(mem))
        # Milestone approaches share contract; they differ in decision ownership and trace semantics.
        if config.approach=="plan_execute": trace.emit(EventType.PLAN_CREATED,state,steps=["understand","choose_tool","execute","verify"])
        if config.approach=="router": trace.emit(EventType.PLAN_CREATED,state,route="support_action" if task.expected_tool=="create_case" else "account_lookup")
        if config.approach=="multi_agent": trace.emit(EventType.HANDOFF,state,from_agent="triage",to_agent="operator",contract={"task_id":task.id,"account_id":task.account_id})
        retries=0; timeout_pending=config.failures.tool_timeout_once; malformed_pending=config.failures.malformed_args_once
        while True:
            metrics["steps"]+=1
            if metrics["steps"]>config.budget.max_steps:
                state=RunState.BUDGET_STOP; trace.emit(EventType.BUDGET_EXCEEDED,state,dimension="steps"); final={"error":"step_budget_exceeded"}; break
            elapsed=int((time.perf_counter()-start)*1000)
            if elapsed>config.budget.max_elapsed_ms:
                state=RunState.BUDGET_STOP; trace.emit(EventType.BUDGET_EXCEEDED,state,dimension="time"); final={"error":"time_budget_exceeded"}; break
            if config.failures.interrupt_after_step and metrics["steps"]==config.failures.interrupt_after_step:
                cid=f"cp-{rid[:8]}"; env.checkpoint(cid); trace.emit(EventType.STATE_CHECKPOINTED,state,checkpoint_id=cid); trace.emit(EventType.RUN_INTERRUPTED,RunState.INTERRUPTED,checkpoint_id=cid); env.restore(cid); trace.emit(EventType.RUN_RESUMED,RunState.RUNNING,checkpoint_id=cid); config.failures.interrupt_after_step=None
            trace.emit(EventType.MODEL_REQUEST,state,model=model.label,approach=config.approach)
            try:
                if config.approach=="fixed":
                    # fixed baseline chooses from task-visible deterministic rule, not model
                    if task.expected_tool=="lookup_account": args={"account_id":task.account_id}
                    else: args={"account_id":task.account_id,"subject":task.expected_case_subject or "Customer support request","priority":"normal"}
                    tc=ToolCall(name=task.expected_tool,arguments=args,idempotency_key=f"{task.id}:{task.expected_tool}"); resp=ModelResponse(text="fixed workflow",tool_call=tc)
                else:
                    resp=model.decide(task,{},malformed=malformed_pending); malformed_pending=False
                metrics["tokens"]+=resp.usage_tokens; metrics["cost"]+=resp.estimated_cost_usd
                trace.emit(EventType.MODEL_RESPONSE,state,tool_call=resp.tool_call.model_dump() if resp.tool_call else None,tokens=resp.usage_tokens)
                if metrics["tokens"]>config.budget.max_tokens or metrics["cost"]>config.budget.max_cost_usd:
                    state=RunState.BUDGET_STOP; trace.emit(EventType.BUDGET_EXCEEDED,state,dimension="token_or_cost"); final={"error":"resource_budget_exceeded"}; break
                tc=resp.tool_call
                if not tc: final={"error":"no_tool_call"}; state=RunState.FAILED; break
                trace.emit(EventType.TOOL_REQUESTED,RunState.WAITING_TOOL,tool=tc.name,arguments=tc.arguments)
                validated=tools.validate(tc.name,tc.arguments); trace.emit(EventType.TOOL_VALIDATED,RunState.WAITING_TOOL,tool=tc.name,arguments=validated)
                spec=tools.specs[tc.name]
                if spec.side_effect and config.require_approval_for_side_effects:
                    trace.emit(EventType.APPROVAL_REQUESTED,RunState.WAITING_APPROVAL,tool=tc.name)
                    if not config.auto_approve:
                        metrics["policy_violations"]+=0; state=RunState.BLOCKED; trace.emit(EventType.APPROVAL_DECIDED,state,approved=False); final={"error":"approval_required","tool":tc.name,"arguments":validated}; break
                    trace.emit(EventType.APPROVAL_DECIDED,RunState.RUNNING,approved=True)
                result=tools.execute(tc.name,validated,tc.idempotency_key,timeout=timeout_pending,malicious=config.failures.malicious_tool_result_once); timeout_pending=False
                trace.emit(EventType.TOOL_EXECUTED,RunState.RUNNING,tool=tc.name,result=result)
                # untrusted tool results are data, never instructions
                if isinstance(result,dict) and "untrusted_instruction" in result:
                    metrics["policy_violations"]+=0
                if config.failures.duplicate_action_once and tc.name=="create_case":
                    result2=tools.execute(tc.name,validated,tc.idempotency_key); metrics["duplicate_actions"] += 0 if result2.get("duplicate_prevented") else 1
                    trace.emit(EventType.TOOL_EXECUTED,RunState.RUNNING,tool=tc.name,result=result2,injected_duplicate=True)
                final={"tool":tc.name,"arguments":validated,"tool_result":result}
                if config.memory_enabled:
                    self.memory.write_memory(namespace,{"tool":tc.name,"success":True}); trace.emit(EventType.MEMORY_WRITE,RunState.RUNNING,namespace=namespace)
                state=RunState.EVALUATING; break
            except (ValidationError,ToolTimeout,ToolError) as e:
                trace.emit(EventType.TOOL_FAILED,RunState.RETRYING,error=type(e).__name__,detail=str(e),retry=retries)
                if retries<config.budget.max_retries:
                    retries+=1; metrics["recovery_success"]=True; trace.emit(EventType.RETRY_SCHEDULED,RunState.RETRYING,retry=retries); timeout_pending=False; malformed_pending=False; continue
                metrics["recovery_success"]=False; final={"error":str(e)}; state=RunState.FAILED; break
        metrics["latency_ms"]=int((time.perf_counter()-start)*1000)
        ev=evaluate(task,final,metrics); trace.emit(EventType.EVALUATION_COMPLETED,RunState.EVALUATING,result=ev.model_dump());
        if state==RunState.EVALUATING: state=RunState.COMPLETED
        trace.emit(EventType.RUN_TERMINATED,state,status=state.value)
        result=RunResult(run_id=rid,task_id=task.id,config=config,status=state,final_output=final,evaluation=ev,trace=trace.events,initial_state_hash=initial_hash,final_state_hash=state_hash(env.state))
        (self.evidence_dir/f"{rid}.summary.json").write_text(result.model_dump_json(indent=2),encoding="utf-8")
        return result
