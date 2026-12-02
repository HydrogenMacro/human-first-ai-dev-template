# AI Engineering Guidelines

These documents are modular policy references. The root `AGENTS.md` contains the always-on contract; agents and commands should load the relevant detailed guideline for the current task rather than injecting every document into every prompt.

| Guideline | Load when |
|---|---|
| `core.md` | General work or uncertainty about the process |
| `decision-making.md` | Requirements, architecture, dependencies, or trade-offs |
| `learning.md` | Learning, explanation, quizzes, or knowledge capture |
| `implementation.md` | A bounded implementation has been explicitly authorized |
| `review.md` | Reviewing code or a proposed change |
| `verification.md` | Tests, static checks, or completion assessment |
| `security-and-data-handling.md` | Trust boundaries, secrets, personal data, or hosted models |
| `efficiency.md` | Choosing workflow depth or reducing process overhead |

When a guideline becomes too long, split it by concern. Keep the index updated. A guideline change should state the observed problem it is intended to solve.
