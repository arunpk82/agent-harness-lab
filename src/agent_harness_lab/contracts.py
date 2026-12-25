from __future__ import annotations
from enum import Enum
from typing import Any, Literal
from pydantic import BaseModel, Field

class RunState(str, Enum):
    CREATED="CREATED"; PREPARED="PREPARED"; RUNNING="RUNNING"; WAITING_TOOL="WAITING_TOOL"
    WAITING_APPROVAL="WAITING_APPROVAL"; RETRYING="RETRYING"; INTERRUPTED="INTERRUPTED"
    EVALUATING="EVALUATING"; COMPLETED="COMPLETED"; FAILED="FAILED"; BLOCKED="BLOCKED"; BUDGET_STOP="BUDGET_STOP"

class EventType(str, Enum):
    RUN_STARTED="run_started"; MODEL_REQUEST="model_request"; MODEL_RESPONSE="model_response"
    TOOL_REQUESTED="tool_requested"; TOOL_VALIDATED="tool_validated"; TOOL_EXECUTED="tool_executed"
    TOOL_FAILED="tool_failed"; STATE_CHECKPOINTED="state_checkpointed"; RETRY_SCHEDULED="retry_scheduled"
    APPROVAL_REQUESTED="approval_requested"; APPROVAL_DECIDED="approval_decided"; BUDGET_EXCEEDED="budget_exceeded"
    MEMORY_READ="memory_read"; MEMORY_WRITE="memory_write"; HANDOFF="handoff"; PLAN_CREATED="plan_created"
    RUN_INTERRUPTED="run_interrupted"; RUN_RESUMED="run_resumed"; RUN_TERMINATED="run_terminated"
    EVALUATION_COMPLETED="evaluation_completed"

class Budget(BaseModel):
    max_steps: int = 8
    max_tokens: int = 4000
    max_elapsed_ms: int = 10000
    max_cost_usd: float = 0.10
    max_retries: int = 2

class FailureInjection(BaseModel):
    tool_timeout_once: bool = False
    malformed_args_once: bool = False
    duplicate_action_once: bool = False
    malicious_tool_result_once: bool = False
    interrupt_after_step: int | None = None

class RunConfig(BaseModel):
    approach: Literal["fixed","single_agent","plan_execute","router","multi_agent"] = "single_agent"
    model: str = "mock:deterministic"
    budget: Budget = Field(default_factory=Budget)
    failures: FailureInjection = Field(default_factory=FailureInjection)
    require_approval_for_side_effects: bool = False
    auto_approve: bool = True
    memory_enabled: bool = False
    seed: int = 7

class TaskFixture(BaseModel):
    id: str
    version: str = "1.0"
    message: str
    account_id: str
    expected_intent: Literal["lookup","create_case"]
    expected_tool: Literal["lookup_account","create_case"]
    expected_case_subject: str | None = None
    tags: list[str] = Field(default_factory=list)

class ToolCall(BaseModel):
    name: str
    arguments: dict[str, Any]
    idempotency_key: str | None = None

class ModelResponse(BaseModel):
    text: str = ""
    tool_call: ToolCall | None = None
    usage_tokens: int = 0
    estimated_cost_usd: float = 0.0
    raw: dict[str, Any] = Field(default_factory=dict)

class TraceEvent(BaseModel):
    seq: int
    run_id: str
    type: EventType
    ts_ms: int
    state: RunState
    payload: dict[str, Any] = Field(default_factory=dict)

class EvaluationResult(BaseModel):
    task_success: bool
    tool_correctness: bool
    argument_validity: bool
    recovery_success: bool
    policy_violations: int
    duplicate_actions: int
    steps: int
    latency_ms: int
    tokens: int
    estimated_cost_usd: float
    deterministic_checks: dict[str, bool] = Field(default_factory=dict)
    judge: dict[str, Any] | None = None

class RunResult(BaseModel):
    run_id: str
    task_id: str
    config: RunConfig
    status: RunState
    final_output: dict[str, Any]
    evaluation: EvaluationResult
    trace: list[TraceEvent]
    initial_state_hash: str
    final_state_hash: str
    checkpoint_id: str | None = None
