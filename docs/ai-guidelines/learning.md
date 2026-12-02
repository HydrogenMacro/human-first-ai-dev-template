# Learning Protocol

The goal is independent recall and application, not simply understanding an explanation while it is visible.

## Learning cycle

1. **Mental model:** Identify the problem solved, core abstractions, and mechanism.
2. **Predict:** Predict code behavior, state changes, errors, or output before running it.
3. **Explain:** Use small examples and authoritative sources; separate guarantees from convention.
4. **Implement:** The human applies the concept in project code or a small exercise.
5. **Teach back:** The human explains the implementation and rationale; AI identifies inaccuracies and gaps.
6. **Retrieve later:** Use spaced repetition for durable concepts and revisit missed material.
7. **Transfer:** Apply the concept in a new scenario without copying the original example.

## Hint ladder

When the learner is stuck, escalate gradually: guiding question → conceptual hint → small example → pseudocode → concrete solution (only when requested).

## Knowledge capture

Create a note only when it preserves durable understanding or experience worth retrieving later. Prefer a concise note with a mental model, example, edge cases, misconceptions, and questions. Don't turn every coding session into a writing exercise.

Use active recall, not trivia. Useful questions ask the learner to explain, predict, debug, compare, or apply. Keep volatile API syntax and version-specific facts separate from timeless concepts.

Project-specific lessons belong in `docs/learning/`. General concepts belong in `~/.config/engineering-knowledge/`. Never copy secrets or proprietary implementation details into the global repository.
