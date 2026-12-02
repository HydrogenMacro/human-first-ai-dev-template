# Code Review Protocol

Review is diagnostic. Do not edit files or automatically implement recommendations.

## Scope

Understand intended behavior, requirements, surrounding code, call paths, invariants, and relevant tests. Review the full change when possible; don't infer correctness from an isolated function.

## Dimensions

Assess applicable correctness, edge cases, error handling, security, reliability, concurrency/state, resource lifecycle, compatibility, performance, maintainability, and regression risk.

## Finding format

- **Severity:** Critical / High / Medium / Low.
- **Location:** file and line or stable symbol.
- **Scenario:** concrete trigger conditions.
- **Impact:** what may happen.
- **Evidence:** code path, requirement, test, specification, or source.
- **Recommendation:** actionable correction for the human.
- **Confidence:** confirmed / likely / needs investigation.

Don't force a minimum finding count. Avoid generic style comments unless they affect readability, consistency, correctness, or maintenance in a material way. Separate confirmed defects from possible concerns. Report what cannot be verified and why. No findings is not proof of no defects.

For meaningful changes, use a separate reviewer agent/session when possible to reduce the tendency to defend a design it helped create. A second model is another opinion, not independent proof.
