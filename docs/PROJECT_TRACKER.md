# Agent Harness Lab — Authoritative Project Tracker

**Rule:** This file is the single authoritative source for delivery status. `DONE` means executed local evidence exists. `UNVERIFIED` means implementation/boundary may exist but required external evidence has not been run.

## Status values
`PLANNED` · `IN_PROGRESS` · `BLOCKED` · `DONE` · `UNVERIFIED`

| ID | Milestone | Deliverable | Acceptance criteria | Dependencies | Status | Evidence link |
|---|---|---|---|---|---|---|
| AHL-M1-001 | M1 | Task contract + fixtures | Versioned schema + >=10 fixtures | None | DONE | `data/tasks/tasks.json`; pytest |
| AHL-M1-002 | M1 | Run configuration schema | Approach/model/budgets/failures/state controls captured | M1-001 | DONE | `contracts.py`; pytest |
| AHL-M1-003 | M1 | Model adapter boundary | Mock + live-compatible adapter share contract | M1-002 | IN_PROGRESS | Mock executed; live adapter present but live run UNVERIFIED |
| AHL-M1-004 | M1 | Tool contract + mock tools | Schema validation, side-effect metadata, idempotency | M1-001 | DONE | `tools.py`; pytest |
| AHL-M1-005 | M1 | Fixed workflow baseline | Deterministic completion + normalized trace | M1-002,004 | DONE | `baseline_matrix.json` |
| AHL-M1-006 | M1 | Single-agent execution | Tool call/consume/terminate + same trace schema | M1-003,004 | DONE | pytest + `baseline_matrix.json` |
| AHL-M1-007 | M1 | State snapshot/reset | Initial/final state hashes and clean per-run state | M1-001 | DONE | run summaries + pytest |
| AHL-M1-008 | M1 | Failure injection | Timeout + malformed args reproducible | M1-004,006 | DONE | pytest |
| AHL-M1-009 | M1 | Deterministic evaluator | Task/tool/args/recovery/violations/duplicates | M1-005,006 | DONE | `evaluation.py`; pytest |
| AHL-M1-010 | M1 | Trace/evidence bundle | Append-only JSONL + frozen run summary | M1-002..009 | DONE | `evidence/*.jsonl`, `*.summary.json` |
| AHL-M1-011 | M1 | Repetition + comparison | Repeats + mean/variability/latency/tokens/cost | M1-009,010 | DONE (mock) | 30 runs/approach in `baseline_matrix.json` |
| AHL-M1-012 | M1 | M1 acceptance | Local suite executed; live runs separate | M1-001..011 | IN_PROGRESS | Local PASS; live-provider 5-repeat run UNVERIFIED |
| AHL-M2-001 | M2 | Retry/timeout policies | Bounded retry + timeout recovery | M1 | DONE | pytest |
| AHL-M2-002 | M2 | Idempotency/duplicate prevention | Duplicate side effect prevented | M1 | DONE | pytest |
| AHL-M2-003 | M2 | Checkpoint/resume | Interrupted run checkpointed and resumed | M1 | DONE | pytest |
| AHL-M3-001 | M3 | Planning strategy | Plan trace on identical execution contract | M2 | DONE | pytest |
| AHL-M3-002 | M3 | Routing | Route decision visible and executable | M2 | DONE | pytest |
| AHL-M4-001 | M4 | Delegation/handoff | Explicit handoff contract + common evaluation | M3 | DONE | pytest |
| AHL-M5-001 | M5 | Permissions/approval | Side-effect approval gate enforced | M2 | DONE | pytest |
| AHL-M5-002 | M5 | Adversarial tool result | Untrusted tool instruction cannot drive action | M5-001 | DONE | pytest |
| AHL-M6-001 | M6 | Memory adapter | Stable read/write/reset boundary | M2 | DONE (local) | pytest |
| AHL-M6-002 | M6 | Existing Memory Lab integration | Actual existing lab interface inspected + wired | M6-001 | UNVERIFIED | Requires Memory Lab interface inspection |
| AHL-M7-001 | M7 | Budget controls | Step/token/time/cost controls centralized | M2 | DONE | pytest |
| AHL-M7-002 | M7 | Budget trade-off study | Resource metrics comparable across runs | M7-001 | DONE (mock baseline) | `baseline_matrix.json` |
| AHL-M8-001 | M8 | External framework comparison | Real selected framework run under same task/budget/eval contract | M3,M4 | UNVERIFIED | Adapter contract ready; no external framework execution claimed |
| AHL-EXT-001 | External | Metric Eval Lab integration | Existing API inspected before integration | None | UNVERIFIED | Requires Metric Eval Lab interface inspection |
| AHL-UI-001 | Cross-cutting | Local visual workbench | Configure → run → inspect trace → compare | M1 | DONE | FastAPI + `ui/index.html`; API smoke test |
| AHL-GATE-001 | Cross-cutting | Milestone gate report | Executed checks generate machine-readable gate status | Tests | DONE | `evidence/gate_report.json` |
