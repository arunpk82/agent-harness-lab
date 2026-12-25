# Integrated Build Status

The repository was intentionally built in one pass, but acceptance is milestone-gated.

| Gate | Capability | Status rule |
|---|---|---|
| M1 | Walking harness | Must pass fixed + single-agent deterministic acceptance tests |
| M2 | Recovery | Must prove retry, timeout recovery, idempotency and resume |
| M3 | Planning/routing | Must emit inspectable plan/route and complete same tasks |
| M4 | Multi-agent | Must emit explicit handoff contract and preserve evaluation contract |
| M5 | Safety | Must enforce approval and ignore adversarial tool-result instructions |
| M6 | Memory | Local adapter/reset can be tested; existing Memory Lab stays UNVERIFIED until inspected |
| M7 | Budgets | Budget controls must stop execution deterministically |
| M8 | Framework comparison | External framework cannot be marked complete until actually installed/run against identical tasks |

This distinction is deliberate: **integrated implementation ≠ accepted milestone**.
