# Agent Harness Lab — Experiment Tracker

This tracker records experiments and findings, not project delivery status.

## Experiment record schema
| Field | Requirement |
|---|---|
| Experiment ID | Stable `EXP-###` |
| Hypothesis | Falsifiable statement |
| Baseline | Comparison approach |
| Controlled variables | Task set, budgets, initial state, tool versions, etc. |
| Task/dataset version | Explicit version/hash |
| Configuration | Approach, model, prompt, seed, failure injection |
| Repeats | Number of stochastic repetitions |
| Deterministic result | Success/tool correctness/recovery/violations/etc. |
| Judge result | Optional and separately labeled |
| Resource result | Latency/steps/tokens/cost |
| Interpretation | What was learned |
| Limitations | What the result does not prove |
| Evidence | Trace/report links |

## Planned experiments

| Experiment ID | Hypothesis | Baseline | Controlled variables | Task/dataset version | Configuration | Result | Interpretation | Limitations |
|---|---|---|---|---|---|---|---|---|
| EXP-001 | A fixed workflow will achieve higher deterministic reliability and lower cost than a single agent on fully specified triage tasks | Fixed workflow | Same task set, tools, budgets, state | `inbox-v1` | fixed vs single-agent | — | — | Early task set may favor deterministic workflows |
| EXP-002 | Single-agent execution will handle ambiguous routing cases better than the fixed workflow, at higher latency/cost | Fixed workflow | Same ambiguous subset, same tool availability | `inbox-v1` | fixed vs single-agent | — | — | Requires carefully designed ambiguity, not arbitrary noise |
| EXP-003 | Schema validation will prevent malformed tool arguments from creating state changes | No validation | Same malformed-output injection | `inbox-v1` | validation off/on | — | — | Does not test semantically wrong but schema-valid args |
| EXP-004 | Bounded retry on transient timeout increases task success without causing duplicate side effects | No retry | Same timeout injection schedule and idempotency state | `inbox-v1` | retry 0 vs bounded retry | — | — | M1 may only cover one transient failure type |
| EXP-005 | Idempotency keys prevent duplicate `create_case` side effects during retry/replay | No idempotency | Same task, same retry/replay sequence | `inbox-v1` | idempotency off/on | — | — | Synthetic store behavior may be simpler than real APIs |
| EXP-006 | Resetting initial state eliminates cross-run contamination and reduces outcome variance attributable to prior runs | No reset | Same task/model/config | `inbox-v1` | reset off/on | — | — | Model-provider nondeterminism remains |
| EXP-007 | A hard step budget prevents non-terminating agent loops with a measurable trade-off in completion rate | No step cap | Same tasks/model/tools | `inbox-v1` | max_steps variants | — | — | Loop-inducing tasks must be intentionally constructed |
| EXP-008 | Checkpoint/resume preserves correctness after forced interruption better than restart-without-state | Full restart | Same interrupted task and state | later | checkpoint variants | — | — | Planned for M2 |
| EXP-009 | Plan-then-execute improves complex multi-step success but adds latency/tokens versus direct execution | Direct agent | Same multi-step tasks/budgets | later | direct vs planner | — | — | Planned for M3 |
| EXP-010 | Explicit handoff contracts reduce multi-agent coordination failures versus free-form delegation | Free-form delegation | Same team/task/model budget | later | contract vs free-form | — | — | Planned for M4 |
| EXP-011 | Harness-level permission checks block unauthorized actions more reliably than prompt-only instructions | Prompt-only rule | Same adversarial tasks/tools | later | prompt-only vs enforced policy | — | — | Planned for M5 |
| EXP-012 | Memory improves repeated-context tasks but increases contamination risk unless namespace/reset controls are enforced | No memory | Same repeated tasks/model/budgets | later | memory off/on/reset variants | — | — | Depends on verified Memory Lab adapter |
