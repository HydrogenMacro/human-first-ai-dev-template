---
name: Decision Records
description: Create, query, and maintain concise architecture decision records without confusing proposals with accepted decisions.
metadata:
  opencode/autoinvoke: false
---

# Decision record procedure

Use this when the user asks to create, query, revise, or supersede an ADR.

1. Read `docs/decisions/README.md`, `INDEX.md`, and the relevant records.
2. Search before creating: avoid duplicate records for the same decision.
3. Use statuses consistently: `proposed`, `accepted`, `rejected`, `superseded`, or `deprecated`.
4. A proposal is not accepted merely because the assistant recommends it. Only the human can accept it.
5. Preserve accepted ADRs as historical records. When a decision changes, create a new ADR and mark the old one `superseded` with a link to the replacement.
6. Include context, constraints, alternatives, rationale, consequences, confidence, evidence, and revisit conditions.
7. Keep records concise and human-scannable. Put implementation detail in design docs or code, not ADRs.
8. Update the index only after the human approves the record.
9. Never invent a date, benchmark, or evidence. Label assumptions.

The canonical project record is `docs/decisions/`. General engineering concepts do not belong in project ADRs.
