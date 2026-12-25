# Agent Harness Lab — Architecture

## 1. Architectural principle
Keep the execution core small, observable, provider-neutral, and deterministic where possible. Framework integrations are adapters around the harness, not the center of the design.

## 2. Logical architecture

```mermaid
flowchart LR
    UI[CLI / Local UI] --> RC[Run Controller]
    RC --> CFG[Experiment Config]
    RC --> EXE[Execution Harness]

    EXE --> AP[Approach Adapter]
    AP --> WF[Fixed Workflow]
    AP --> SA[Single-Agent Loop]
    AP -. later .-> MA[Multi-Agent / Framework Adapters]

    EXE --> MAI[Model Adapter Interface]
    MAI --> MOCK[Mock Model]
    MAI --> LIVE[Live Provider Adapter]

    EXE --> TI[Tool Interface]
    TI --> MOCKAPI[Mock APIs]
    TI --> INBOX[Synthetic Inbox]
    TI --> DOCS[Local Documents]
    TI --> REPO[Disposable Repo]

    EXE --> SM[State Manager]
    SM --> CP[Checkpoints]
    SM --> RESET[Reset / Snapshot]
    SM -. interface only .-> MEM[Memory Lab Adapter]

    EXE --> CTRL[Execution Controls]
    CTRL --> BUD[Budgets]
    CTRL --> RETRY[Retry / Timeout]
    CTRL --> PERM[Permissions / Approval]
    CTRL --> TERM[Termination]

    EXE --> TRACE[Trace Recorder]
    TRACE --> STORE[(SQLite + JSONL artifacts)]

    STORE --> EVAL[Evaluation Interface]
    EVAL --> DET[Deterministic Checks]
    EVAL -. optional .-> JUDGE[Model Judge]
    EVAL -. interface only .-> MEL[Metric Eval Lab Adapter]

    EVAL --> COMP[Comparison / Learning Record]
    COMP --> UI
```

## 3. Core components

### Run Controller
Creates a run from a frozen experiment configuration, allocates IDs, snapshots initial state, starts execution, and closes the evidence bundle.

### Execution Harness
Owns the execution loop and emits normalized events independent of the chosen model or framework.

Recommended normalized event types for early milestones:
- `run_started`
- `model_request`
- `model_response`
- `tool_requested`
- `tool_validated`
- `tool_executed`
- `tool_failed`
- `state_checkpointed`
- `retry_scheduled`
- `approval_requested`
- `budget_exceeded`
- `run_terminated`
- `evaluation_completed`

### Approach Adapter
Presents different orchestration strategies through a common interface. Begin with:
1. fixed workflow;
2. single-agent loop.

Later add planning, router/delegation, multi-agent, and external framework adapters only when there is an experiment requiring them.

### Model Adapter Interface
Minimum conceptual contract:
- `generate(messages, tools, response_schema, config) -> ModelResponse`
- exposes provider/model metadata;
- supports deterministic mock behavior;
- clearly marks live vs mock runs.

### Tool Interface
Each tool declares:
- name/version;
- argument schema;
- permission class;
- side-effect class;
- idempotency strategy;
- timeout policy.

### State Manager
Owns per-run mutable state, snapshots, checkpoints, restore, and clean reset. Memory integration remains a boundary interface until inspected.

### Execution Controls
Centralized controls, not prompt-only conventions:
- max steps;
- max tokens;
- max elapsed time;
- max estimated cost;
- retry limits/backoff;
- approval requirements;
- tool allow/deny rules;
- duplicate-action keys;
- termination conditions.

### Trace Recorder
Append-only normalized event trace plus run summary. Traces should contain enough information to reconstruct what the harness believed, requested, validated, executed, and observed.

### Evaluation Interface
Runs deterministic checks first. Model-judge evaluation is optional, separate, and explicitly labeled.

## 4. Recommended local-first stack
- Python 3.12
- Pydantic for schemas/config validation
- SQLite for run/experiment metadata
- JSONL for event traces and portable evidence bundles
- pytest for deterministic acceptance checks
- FastAPI later if a local API/UI boundary is useful
- lightweight local web UI only after the CLI execution path is reliable

## 5. Cross-lab boundaries
### Memory Lab
Use a narrow interface such as `read_context`, `write_memory`, `reset_namespace`. Do not assume implementation details until inspected.

### Metric Eval Lab
Use a narrow interface such as `evaluate(run_artifact, metric_set)`. Deterministic harness checks remain local even when external evaluation is connected.

## 6. Security boundary
All early experiments operate only on owned synthetic/disposable environments. Tools requiring side effects must declare their side-effect class and, where configured, pass an approval gate before execution.
