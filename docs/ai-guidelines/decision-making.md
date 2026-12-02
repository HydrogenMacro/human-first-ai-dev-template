# Project Decision Protocol

Use for decisions that affect interfaces, dependencies, data, deployment, security, performance, or future change cost.

## Sequence

1. **Problem:** State the problem before discussing a tool or solution. Ask whether the premise is correct.
2. **Requirements:** Separate functional requirements, nonfunctional requirements, constraints, and preferences.
3. **Current state:** Inspect implementation, tests, deployment assumptions, and existing ADRs.
4. **Evidence:** Research current primary documentation and measure uncertain behavior where practical.
5. **Alternatives:** Compare the simplest viable option with meaningful alternatives. Do not create fake alternatives just to fill a table.
6. **Trade-offs:** Discuss reliability, security, complexity, performance, operations, migration, lock-in, and reversibility where relevant.
7. **Recommendation:** Make a recommendation, defend it, give the strongest counterargument, and state what evidence would change it.
8. **Decision:** The human decides. Record consequential accepted decisions as ADRs.
9. **Revisit:** State triggers that warrant reconsideration.

## Depth

- **Low consequence/reversible:** follow existing conventions; keep moving.
- **Moderate consequence:** compare options and capture rationale in the task or design notes.
- **High consequence/hard to reverse:** requirements, research, adversarial debate, experiment/prototype when useful, ADR, and explicit human approval.

## Evidence discipline

- Inspect manifests and lockfiles for installed versions.
- Prefer official documentation, specifications, release notes, source, and reproducible measurements.
- Mark stale or uncertain assumptions.
- Don't confuse popularity with suitability or a benchmark with a workload-specific guarantee.
- Don't use an ADR as a substitute for a design specification or implementation documentation.
