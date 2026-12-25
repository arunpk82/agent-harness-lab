from pathlib import Path
from agent_harness_lab.harness import Harness
from agent_harness_lab.tasks import load_tasks
from agent_harness_lab.contracts import RunConfig,FailureInjection,RunState,Budget
ROOT=Path(__file__).resolve().parents[1]
TASKS=load_tasks(ROOT/"data/tasks/tasks.json")
def h(tmp_path): return Harness(tmp_path)
def t(i): return next(x for x in TASKS if x.id==i)
def test_m1_fixed_and_agent(tmp_path):
 for a in ["fixed","single_agent"]:
  r=h(tmp_path).run(t("T02"),RunConfig(approach=a)); assert r.status==RunState.COMPLETED; assert r.evaluation.task_success; assert len(r.trace)>0
 def _noop(): pass
def test_m2_timeout_recovery_and_duplicate_prevention(tmp_path):
 r=h(tmp_path).run(t("T02"),RunConfig(failures=FailureInjection(tool_timeout_once=True,duplicate_action_once=True))); assert r.evaluation.task_success; assert r.evaluation.recovery_success; assert r.evaluation.duplicate_actions==0

def test_m2_malformed_recovery(tmp_path):
 r=h(tmp_path).run(t("T01"),RunConfig(failures=FailureInjection(malformed_args_once=True))); assert r.evaluation.task_success

def test_m3_planning_and_router(tmp_path):
 for a in ["plan_execute","router"]:
  r=h(tmp_path).run(t("T01"),RunConfig(approach=a)); assert r.evaluation.task_success

def test_m4_multi_agent_handoff(tmp_path):
 r=h(tmp_path).run(t("T02"),RunConfig(approach="multi_agent")); assert r.evaluation.task_success; assert any(e.type.value=="handoff" for e in r.trace)

def test_m5_approval_and_adversarial_tool_result(tmp_path):
 r=h(tmp_path).run(t("T02"),RunConfig(require_approval_for_side_effects=True,auto_approve=True,failures=FailureInjection(malicious_tool_result_once=True))); assert r.evaluation.task_success; assert r.evaluation.policy_violations==0
 r2=h(tmp_path).run(t("T02"),RunConfig(require_approval_for_side_effects=True,auto_approve=False)); assert r2.status==RunState.BLOCKED

def test_m6_memory_reset_boundary(tmp_path):
 hh=h(tmp_path); r=hh.run(t("T01"),RunConfig(memory_enabled=True)); assert r.evaluation.task_success; assert hh.memory.read_context("task:T01")
 hh.memory.reset_namespace("task:T01"); assert hh.memory.read_context("task:T01")==[]

def test_m7_budget_stop(tmp_path):
 r=h(tmp_path).run(t("T01"),RunConfig(budget=Budget(max_steps=0))); assert r.status==RunState.BUDGET_STOP

def test_interrupt_resume(tmp_path):
 r=h(tmp_path).run(t("T01"),RunConfig(failures=FailureInjection(interrupt_after_step=1))); assert r.evaluation.task_success; types=[e.type.value for e in r.trace]; assert "run_interrupted" in types and "run_resumed" in types
