# Agent Harness Lab — Decisions and Risks

## Decision log

| Decision ID | Decision | Rationale | Consequence | Status |
|---|---|---|---|---|
| ADR-001 | Build a small native harness before comparing frameworks | Learning execution mechanics is the objective; starting with frameworks can hide control flow | Framework work deferred to later milestones | Accepted |
| ADR-002 | Use one authoritative project tracker | Prevent status drift across PRD, milestone, and architecture docs | `PROJECT_TRACKER.md` owns delivery status | Accepted |
| ADR-003 | Start with fixed workflow vs one single-agent loop | Creates an interpretable baseline and exposes the cost of agent autonomy | Multi-agent deferred | Accepted |
| ADR-004 | Keep model providers behind adapters | Avoid provider lock-in and separate harness behavior from model behavior | At least mock + one live provider in M1 | Accepted |
| ADR-005 | Deterministic checks are primary; judges are secondary | Many harness properties are objectively testable and should not depend on another model | Judge outputs stored separately | Accepted |
| ADR-006 | Store normalized append-only traces | Enables debugging, reproducibility, comparison, and evidence | All approaches must emit common events | Accepted |
| ADR-007 | Reset state between controlled experiments | Prevent contamination and improve causal interpretation | Initial-state version/hash becomes mandatory run metadata | Accepted |
| ADR-008 | Existing labs are integration boundaries until inspected | Avoid invented API assumptions or accidental rewrites | Memory/Metric Eval capabilities remain `UNVERIFIED` | Accepted |
| ADR-009 | M1 uses a synthetic inbox task | Small but sufficiently rich for tool choice, arguments, side effects, failures, and metrics | More complex environments deferred | Accepted |

## Risk / dependency register

| Risk ID | Risk / dependency | Impact | Mitigation / design response |
|---|---|---|---|
| R-001 | Machine resources differ from planning assumption | Local model or Docker choices may be unsuitable | Keep M1 provider-neutral and lightweight; confirm machine before build |
| R-002 | Live model access/cost varies | Reproducibility and budget may suffer | Mock adapter mandatory; record provider/model; per-run budgets |
| R-003 | Provider models change silently | Historical comparisons can become noisy | Record provider/model/version metadata and experiment date; preserve traces |
| R-004 | Synthetic tasks are too easy | Misleading reliability conclusions | Add ambiguity/failure cases progressively; state limitations in every experiment |
| R-005 | Agent prompts absorb control responsibilities | Reliability appears better than architecture warrants | Enforce budgets, permissions, validation, idempotency in harness code |
| R-006 | Trace data becomes too verbose or inconsistent | Debugging and comparison degrade | Normalize event schema; store raw provider payload only as optional attachment |
| R-007 | External lab interfaces are assumed incorrectly | Integration churn | Inspect before integrating; maintain narrow adapter contracts |
| R-008 | Framework comparison becomes the project | Learning objective gets diluted | No framework expansion without a specific experiment question |
| R-009 | Stochastic results are over-generalized | Incorrect conclusions | Require repeats, variability reporting, and stated limitations |
| R-010 | Simulated success is mistaken for evidence | False completion claims | Tracker requires executed acceptance evidence before `DONE` |
