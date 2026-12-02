---
name: Documentation Research
description: Verify external APIs and technical behavior against installed versions and primary sources.
metadata:
  opencode/autoinvoke: false
---

# Documentation research procedure

1. Identify the exact library/framework and installed version from manifests and lockfiles.
2. Search the official documentation for that version. Use Context7 when available; resolve the exact library ID if the tool requires it.
3. Ask narrow, concept-specific documentation questions. Do not combine unrelated APIs in one query.
4. For behavior not covered by docs, inspect release notes, source code, tests, specifications, or reproducible examples.
5. State the version and cite/link sources. Distinguish documented guarantees from examples, conventions, and assumptions.
6. If docs and installed behavior appear inconsistent, report the discrepancy rather than choosing whichever answer is convenient.
7. Never invent a symbol, signature, configuration key, or compatibility claim.

Use primary sources. A recent search result is not sufficient evidence that the documentation matches the project's installed version.
