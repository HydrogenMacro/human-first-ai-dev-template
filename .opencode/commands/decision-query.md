---
description: Search and summarize project decisions and relevant global engineering knowledge.
---


Question: $ARGUMENTS

Use `@decision-records`.

Search `docs/decisions/` first, including status and supersession metadata. Then consult only relevant files in the named `engineering-knowledge` reference (`~/.config/engineering-knowledge`) when useful. Do not read the entire global repository. Distinguish accepted, proposed, rejected, and superseded decisions. Answer with links/paths to source records, conflicts, assumptions, and stale decisions. Project ADRs are authoritative for this project; global notes are general reference material, not project policy. Do not modify files.
