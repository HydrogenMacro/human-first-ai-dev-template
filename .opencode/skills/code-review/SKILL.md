---
name: Code Review
description: Review changes for concrete defects and risk without implementing fixes.
metadata:
  opencode/autoinvoke: false
---

# Code review procedure

1. Establish the intended behavior, changed scope, and relevant invariants.
2. Inspect surrounding code and call paths, not only the diff.
3. Inspect related tests and identify what they do and do not cover.
4. Evaluate applicable boundary conditions, failure paths, state/concurrency, security boundaries, and regressions.
5. Report actionable findings with location, scenario, impact, evidence, recommendation, and confidence.
6. Separate confirmed defects from hypotheses and questions.
7. Do not use forced finding quotas; do not omit material risks to be agreeable.
8. Do not fix findings during a review. The human decides which findings to address.
9. State review limits explicitly. Absence of findings is not proof of correctness.
