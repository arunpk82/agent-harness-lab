# Agent Harness Lab — Phase 1 Plan

**Purpose:** Build a personal, local-first experimental workbench for understanding reliable agent execution: how it works, why it fails, and when to use each execution pattern.

## Current phase
Planning only. No application implementation is included in this package.

## Authoritative status source
`PROJECT_TRACKER.md` is the only authoritative source for project delivery status. Other files define intent, design, experiments, and decisions but must not duplicate milestone status.

## Files
- `PRD.md` — product requirements and learning objectives
- `ARCHITECTURE.md` — target architecture and interfaces
- `MILESTONES.md` — milestone sequence and acceptance intent
- `PROJECT_TRACKER.md` — authoritative delivery tracker
- `EXPERIMENT_TRACKER.md` — experiment hypotheses and run records
- `LEARNING_COVERAGE.md` — concept → experiment → observable proof
- `DECISIONS_AND_RISKS.md` — decision log plus risks/dependencies

## Assumptions to confirm before M1 build
These defaults are intentionally conservative and do not block planning.

1. **Machine:** macOS on Apple Silicon, 16 GB+ RAM, Python 3.12; Docker available but not required.
2. **Models:** M1 supports a deterministic mock model plus one live provider through an adapter. Default live provider can be OpenAI, Gemini, or Groq depending on the key already available.
3. **Compute/cost budget:** local-first; target live-model spend below **USD 25/month** during early milestones, with explicit per-run budget caps.
4. **Storage:** local filesystem + SQLite for metadata/traces in early milestones.
5. **UI:** start with a small local web UI only after the execution core is working; CLI/API remain first-class for reproducibility.

If the machine, model access, or budget differs materially, update these assumptions before M1 implementation.
