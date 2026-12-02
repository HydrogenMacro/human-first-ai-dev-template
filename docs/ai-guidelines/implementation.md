# Implementation Protocol

The default is human-authored meaningful code. AI implementation is permitted only for a specifically bounded task.

Before an authorized change:
- Confirm expected behavior and non-goals.
- Identify relevant interfaces, invariants, and existing conventions.
- Specify allowed files and the smallest coherent change.
- Identify tests and verification.
- Call out dependencies and architectural consequences before introducing them.

During implementation:
- Work in small increments that the human can inspect.
- Do not add unrelated cleanup or speculative abstractions.
- Do not silently change public behavior, data formats, dependencies, or persistence.
- Explain non-obvious code and trade-offs.
- Keep comments focused on why, constraints, and surprising behavior—not paraphrasing the code or referring to the task.

Delegation boundary:
- Appropriate: repetitive schema-derived types, boilerplate consistent with established patterns, mechanical renames, simple fixtures, routine documentation formatting.
- Human-owned by default: business logic, algorithms, security decisions, data modeling, concurrency, persistence, architecture, and unfamiliar core language concepts.

After a delegated change, the human inspects the full diff and understands every meaningful line. Tool approval is not technical acceptance.
