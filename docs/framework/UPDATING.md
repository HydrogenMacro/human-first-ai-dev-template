# Updating the Framework

Treat this project template as a versioned starter kit. A copied project does not automatically receive future template changes.

## Recommended maintenance

1. Keep one canonical template repository as the source of new-project scaffolding.
2. Change rules only after identifying a real failure, recurring friction, or new requirement.
3. Update `docs/framework/CHANGELOG.md` and `docs/framework/VERSION`.
4. Test changes in a disposable copy or a low-risk project using `agent-evaluation.md`.
5. For existing projects, compare the template and project files with Git diff or a three-way merge. Do not overwrite project-specific `AGENTS.md`, `opencode.jsonc`, architecture docs, or ADRs.
6. If a change is only a project-specific convention, do not promote it into the global template.

## Where a change belongs

- Always-on principle: root `AGENTS.md`.
- Detailed policy: `docs/ai-guidelines/`.
- Role/permission: `.opencode/agents/`.
- Repeatable interaction: `.opencode/commands/`.
- Reusable procedure: `.opencode/skills/`.
- Project fact: relevant project documentation.
- Cross-project concept: `~/.config/engineering-knowledge/`.

Avoid creating a custom VS Code extension, database, or agent framework until a repeated, specific limitation of the existing OpenCode/VS Code workflow justifies it.
