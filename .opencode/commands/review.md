---
description: Run an independent read-only review of current changes or a specified target.
---


Review scope: $ARGUMENTS

Use `@code-review` and the reviewer subagent. Do not modify files or run shell commands. Inspect the current diff if available; otherwise inspect the named target and its surrounding code. First understand intended behavior and relevant requirements. Focus on concrete correctness, security, reliability, concurrency/state, performance, and regression risks. Report actionable findings with severity, location, scenario, impact, evidence, recommendation, and confidence. Separate confirmed defects from potential concerns. State what could not be verified. Do not manufacture findings to meet a quota and do not claim the code is bug-free.
