# Agent Harness Lab — Milestone Plan

Project delivery status lives only in `PROJECT_TRACKER.md`.

## M1 — Walking harness: fixed workflow vs single agent
**Goal:** establish a small but real end-to-end experiment loop.

### Deliverables
- one owned task environment;
- one deterministic fixed-workflow baseline;
- one single-agent execution path;
- mock model adapter plus one live-provider adapter;
- two tools with JSON-schema validation;
- normalized event tracing;
- run state snapshot/reset;
- deterministic evaluator;
- at least two failure injectors;
- repeated-run comparison report;
- CLI run instructions and evidence bundle.

### Recommended M1 task
**Synthetic support inbox triage + action**

Given one synthetic email/request, the system must:
1. inspect the message;
2. classify intent;
3. select one of two mock tools (`lookup_account`, `create_case`);
4. validate arguments;
5. perform the action in a synthetic state store;
6. produce a structured final result.

Why this task works: it is small, has real tool choice, observable correctness, controlled side effects, argument validation, and clear opportunities for timeout/malformed-response injection.

### M1 comparison
Run the identical task set under the same budgets using:
- **A:** fixed deterministic workflow;
- **B:** single-agent tool-calling loop.

Compare success, tool correctness, invalid arguments, recovery, latency, steps, tokens, and estimated cost.

### M1 failure injection
Minimum:
- tool timeout;
- malformed tool arguments.

Optional third:
- duplicate `create_case` attempt protected by an idempotency key.

### M1 acceptance
- At least 10 versioned synthetic tasks.
- Identical tasks/configurable budgets can be run through both approaches.
- Complete trace is preserved for every run.
- Initial state can be reset and verified before each run.
- Deterministic checks distinguish correct and incorrect outcomes.
- Failure injectors create observable expected-vs-actual behavior.
- At least 5 repeated live-model runs are supported for one stochastic task/configuration.
- Mock and live runs are visibly labeled.
- No completion claim without executed acceptance evidence.

## M2 — Control and recovery
Retries, timeouts, idempotency, duplicate-action prevention, interruption, checkpoints, and resumption.

## M3 — Planning and routing
Compare direct execution, plan-then-execute, and routing across identical task sets.

## M4 — Delegation and multi-agent handoffs
Introduce role separation, handoff contracts, shared/isolated state, and termination failure analysis.

## M5 — Permissions, approvals, and adversarial execution
Tool permissions, human approval gates, sandbox boundaries, prompt/tool-result injection, unauthorized-action attempts.

## M6 — Memory integration
Connect the Memory Lab behind an adapter and test when memory improves or harms execution; include contamination/reset experiments.

## M7 — Budget-aware execution
Controlled token/time/step/cost budgets; quality-vs-resource trade-off experiments and budget-triggered termination/escalation.

## M8 — Framework comparison
Only after the native harness is understood: compare selected frameworks/adapters on identical tasks, traces, and budgets.
