# Agent Harness Lab — PRD

## 1. Product intent
A personal experimental workbench for developing demonstrable expertise in reliable agentic AI by running controlled, inspectable, reproducible execution experiments in environments fully owned by the user.

The lab must make it possible to answer three questions for any agent pattern:

1. **How does it execute?**
2. **Why does it succeed or fail?**
3. **When is it the right pattern to use?**

## 2. Primary users
| User | Need |
|---|---|
| Lab owner / AI systems practitioner | Design, run, inspect, compare, and explain agent execution experiments |
| Technical reviewer / interviewer | Inspect evidence that a claimed learning or capability was demonstrated, not merely described |

## 3. Learning objectives
The lab should build evidence-backed understanding of:
- fixed workflow vs single-agent vs multi-agent execution;
- tool choice, argument validation, structured output, and tool-result handling;
- planning, routing, delegation, handoffs, and termination;
- state, checkpoints, interruption, resumption, and memory integration;
- retries, timeouts, idempotency, duplicate-action prevention, and recovery;
- permissions, approval gates, sandbox boundaries, and adversarial inputs;
- token, time, step, and cost budgets;
- tracing, debugging, latency, and resource use.

## 4. Core experiment questions
1. When does a deterministic workflow outperform an agent on reliability, cost, and latency?
2. When does an agent justify its extra variability and control complexity?
3. Which failures are model failures versus harness/control failures?
4. Which safeguards prevent incorrect or unauthorized tool use?
5. What minimum state is required for interruption and safe resumption?
6. Which retry policies improve success without amplifying duplicate-action risk?
7. How do planning/delegation strategies change success, cost, latency, and failure modes?
8. Which signals best predict when execution should terminate, escalate, or request human approval?

## 5. In scope
- Controlled task environments owned by the lab: mock APIs, synthetic inboxes, local documents, disposable repositories.
- Pluggable execution approaches beginning with a fixed workflow and one single-agent loop.
- Deterministic validators plus optional model-judge evaluation.
- Failure injection: timeouts, malformed responses, interrupted execution, duplicate-action risk, unauthorized-action attempts.
- Full execution traces containing expected and actual behavior.
- Repeated stochastic runs with variability reporting.
- State reset between experiments.
- Provider-neutral model interface.
- Simple interfaces to existing Memory Lab and Metric Eval Lab without assuming their internal APIs.

## 6. Explicitly out of scope for early milestones
- Employer code, systems, datasets, credentials, or proprietary workflows.
- Building a general-purpose agent framework.
- Broad framework benchmarking before the baseline harness is understood.
- Production multi-tenancy, enterprise IAM, distributed orchestration, or cloud-scale deployment.
- Reimplementing Memory Lab or Metric Eval Lab.
- Claiming reliability from simulated or generated results without executed evidence.

## 7. Required user flow
**Select task → configure approach → run → inspect execution → compare results → record learning**

## 8. Measurement model
Every comparable run should capture:

### Deterministic
- task success / failure;
- expected tool vs actual tool;
- argument schema validity;
- policy violation count;
- duplicate side-effect attempts;
- recovery success;
- steps;
- latency;
- tokens;
- estimated cost.

### Model-judge, where required
- semantic correctness;
- completeness;
- appropriateness of plan / reasoning outcome;
- quality of final answer.

Judge results must never overwrite deterministic checks; they remain separately labeled.

## 9. Reproducibility requirements
Each run records:
- model provider, model ID/version where exposed;
- prompt/system instruction version;
- task/dataset version;
- harness configuration;
- tool versions;
- initial state snapshot/hash;
- random seed where applicable;
- timestamps;
- trace ID;
- final state snapshot/hash.

Stochastic experiments must support repeated runs and variability summaries.

## 10. Measurable acceptance criteria for Phase 1 design
- One authoritative project tracker exists.
- Every in-scope learning concept maps to at least one planned experiment.
- M1 can demonstrate one identical task run through a fixed baseline and a single-agent approach.
- M1 includes deterministic acceptance checks, complete traces, state reset, and at least two injected failure modes.
- Model provider and task environment are replaceable behind explicit interfaces.
- Mock-model results and live-model results are clearly distinguishable.
- No dependency on employer systems or code exists.
