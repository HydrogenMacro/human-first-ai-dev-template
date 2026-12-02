# Efficiency Without Losing Understanding

## Choose the smallest adequate workflow

- **Fast path:** low-risk, reversible, familiar changes. No ADR, deep research, or quiz by default.
- **Standard path:** features and integrations. Investigate, plan, implement incrementally, review, verify.
- **Deep path:** consequential or hard-to-reverse changes. Formal requirements, evidence, debate, prototype/measurement, ADR, adversarial review, and risk-based verification.

## Reduce friction

- Keep project facts in concise `AGENTS.md`, README, architecture, and testing docs.
- Use commands for repetitive interaction patterns; avoid repeatedly pasting long prompts.
- Attach only relevant files/context. More context is not always better context.
- Parallelize independent research only when it materially reduces latency or improves coverage.
- Prefer objective checks and reproducible scripts over prolonged speculation.
- Use small Git diffs and coherent commits as checkpoints.
- Keep a short list of frequent project commands in `docs/quality/testing.md`.
- Avoid routine knowledge capture, quizzes, or ADRs for trivial work.
- Do not build custom extensions or a database until repeated friction demonstrates a concrete need.

Measure whether the process is working by asking periodically: Is independent capability increasing? Is AI finding real issues? Is decision quality improving? Is the workflow still faster than doing the same work without the system? Remove process that does not help.
