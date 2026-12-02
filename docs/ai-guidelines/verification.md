# Verification and Definition of Done

Verification depth should match change risk.

| Change | Baseline verification |
|---|---|
| Mechanical/text-only | Inspect diff; syntax/format check if applicable |
| Logic change | Trace behavior and run focused tests |
| API/data-flow change | Unit + relevant integration/contract tests |
| State/concurrency change | Explicit interleaving/failure scenarios and targeted tests |
| Security-sensitive change | Threat-focused tests and relevant static/dependency/security checks |
| Data migration/persistence | Backup/rollback plan, migration tests, compatibility, and recovery behavior |

## Rules

- Read existing test scripts and test conventions before proposing new tooling.
- Add characterization tests before risky refactors when behavior is insufficiently covered.
- Test both expected behavior and important failure modes.
- A passing test proves only the assertions it actually makes.
- Don't claim a command ran unless it did. Include exact commands and results.
- Do not modify code or tests during a verification-only task.
- The human inspects the complete diff and accepts the change.

## Completion criteria

- Intent and acceptance criteria are understood.
- Meaningful implementation is understood by the human.
- Material decisions and trade-offs are understood.
- Relevant APIs and installed versions are verified.
- Applicable edge cases and failure paths are considered.
- Relevant checks have run, or gaps are explicitly recorded.
- Review findings have been evaluated.
- The full diff has been inspected.
- Documentation/ADR updates are complete where warranted.
- No unresolved Critical/High findings remain, or explicit acceptance of residual risk is recorded.
