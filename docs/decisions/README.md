# Architecture Decision Records

ADRs document consequential project decisions and their rationale. They are human-readable historical records, not implementation specifications.

## When to create one

Create an ADR when a decision changes architecture, data/persistence, security boundaries, public interfaces, dependencies with meaningful lock-in, operational requirements, or future migration cost. Do not create one for naming, small local implementation details, or readily reversible choices.

## Lifecycle

Allowed statuses: `proposed`, `accepted`, `rejected`, `superseded`, `deprecated`.

- A recommendation is not accepted until the human decides.
- Accepted records are historical. Do not rewrite them to match later thinking.
- When a decision changes, create a new ADR and mark the previous one `superseded`, linking to the replacement.
- Update `INDEX.md` after a human-approved record is written.

## Naming and metadata

Use `ADR-NNN-short-kebab-title.md`, sequential within this repository. Include YAML frontmatter with `id`, `title`, `status`, `date`, and `tags`; optionally use `confidence`, `supersedes`, and `related`.

## Authoring checklist

- State the problem and context before the solution.
- Include requirements/decision drivers and constraints.
- Compare viable alternatives, including the simplest adequate option.
- Explain the decision and consequences/trade-offs.
- Mark assumptions, evidence, confidence, and revisit conditions.
- Keep the record concise and link to relevant architecture docs or source material.

## Human review

AI may research and draft an ADR. The human reviews and accepts it. Never treat an AI-generated draft as an accepted decision.
