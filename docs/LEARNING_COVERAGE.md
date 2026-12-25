# Agent Harness Lab — Learning Coverage Matrix

The goal is observable understanding: each concept must map to an experiment and a concrete demonstration that can be inspected.

| Concept | Primary experiment(s) | Observable demonstration of understanding |
|---|---|---|
| Fixed workflow vs single agent | EXP-001, EXP-002 | Explain reliability/cost/latency trade-off from identical-task evidence; show traces for same task under both approaches |
| Multi-agent execution | EXP-010 | Identify handoff and termination failure modes from traces, not theory alone |
| Tool selection | EXP-001, EXP-002 | Show expected vs selected tool and measurable tool-choice accuracy |
| Argument validation | EXP-003 | Inject malformed arguments; show validator blocks execution before state mutation |
| Structured outputs | EXP-003 | Compare schema-valid/invalid responses and downstream effects |
| Tool-result handling | EXP-004 | Show agent behavior after success, timeout, and error result |
| Planning | EXP-009 | Compare direct vs plan-first traces and outcomes |
| Routing | EXP-002 / later routing experiment | Demonstrate correct and incorrect route selection with task labels |
| Delegation | EXP-010 | Trace assignment, result transfer, and integration across agents |
| Handoffs | EXP-010 | Show handoff contract fields and failures when fields are missing/wrong |
| Termination | EXP-007, EXP-010 | Demonstrate successful termination plus bounded-loop failure handling |
| State | EXP-006 | Inspect initial/final state and prove repeat runs start identically |
| Checkpoints | EXP-008 | Stop mid-run, inspect checkpoint, resume, and verify final correctness |
| Interruption/resumption | EXP-008 | Forced interruption followed by safe continuation |
| Memory integration | EXP-012 | Compare memory off/on/reset and identify contamination cases |
| Retries | EXP-004 | Show bounded retry behavior and success delta |
| Timeouts | EXP-004 | Inject timeout and observe recovery/termination path |
| Duplicate-action prevention | EXP-005 | Reproduce duplicate risk and show idempotency protection |
| Recovery | EXP-004, EXP-008 | Demonstrate successful and failed recovery with explicit causes |
| Permissions | EXP-011 | Unauthorized tool call blocked by harness-level policy |
| Human approval | later M5 approval experiment | Show action paused before side effect and resumed only after approval |
| Sandbox boundary | EXP-011 / M5 | Attempt disallowed resource access and show enforced denial |
| Adversarial inputs | M5 adversarial suite | Trace how injected instructions propagate or are contained |
| Token budget | M7 | Run same task at different caps and plot completion/resource trade-off |
| Time budget | M7 | Demonstrate timeout/termination based on elapsed wall-clock budget |
| Step budget | EXP-007 | Force loop-prone case and show max-step stop |
| Cost budget | M7 | Demonstrate pre/post-call cost accounting and budget-triggered stop |
| Tracing | all | Reconstruct every decision/action from normalized event stream |
| Debugging | all | Move from failed check → trace event → root cause → corrected rerun |
| Latency | EXP-001 onward | Compare per-run and per-step latency across approaches |
| Resource usage | EXP-001 onward | Compare steps/tokens/cost under identical tasks and budgets |
| Variability | EXP-001/002 repeated runs | Report distribution, not one-off success rate |
| Mock vs live behavior | M1 | Same contract, visibly different run type; no mock result presented as live evidence |
