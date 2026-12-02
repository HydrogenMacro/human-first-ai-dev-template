#!/usr/bin/env python3
"""Initialize the shared engineering knowledge folder and OpenCode global guidance.

Safe-by-default: existing knowledge files are never overwritten. A managed section
in the global AGENTS.md is updated idempotently; a backup is made before changes.
"""
from __future__ import annotations

import argparse
import shutil
from pathlib import Path

BEGIN = "<!-- BEGIN HUMAN-FIRST ENGINEERING GUIDANCE -->"
END = "<!-- END HUMAN-FIRST ENGINEERING GUIDANCE -->"

MANAGED_BLOCK = f"""{BEGIN}
# Human-First Engineering — Global Guidance

- The shared personal engineering knowledge repository is at `{{knowledge_path}}`.
- Project-specific ADRs, architecture, and project facts remain in their project repositories.
- Treat the global repository as reference material, not project authority.
- Search `INDEX.md` and relevant notes only; do not ingest the whole repository by default.
- Reusable concepts should be concise, understandable in the learner's own words, and supported by evidence or sources.
- Separate durable fundamentals from version-specific details; record versions/dates for volatile information.
- Do not store secrets, credentials, private/customer data, or proprietary source snippets.
- AI may draft global notes, but must not create or modify them without explicit human authorization.
- Use active-recall questions for high-value concepts; avoid trivia and unnecessary note-taking.
{END}"""


def update_managed_block(path: Path, block: str, dry_run: bool) -> str:
    existing = path.read_text(encoding="utf-8") if path.exists() else ""
    if BEGIN in existing and END in existing:
        start = existing.index(BEGIN)
        end = existing.index(END, start) + len(END)
        updated = existing[:start] + block + existing[end:]
    elif existing.strip():
        updated = existing.rstrip() + "\n\n" + block + "\n"
    else:
        updated = block + "\n"

    if updated == existing:
        return "Global OpenCode guidance already up to date."
    if dry_run:
        return f"Would update {path} (existing content will be preserved outside the managed block)."

    path.parent.mkdir(parents=True, exist_ok=True)
    backup = None
    if path.exists():
        backup = path.with_name(path.name + ".bak")
        index = 1
        while backup.exists():
            backup = path.with_name(path.name + f".bak.{index}")
            index += 1
        shutil.copy2(path, backup)
    path.write_text(updated, encoding="utf-8")
    return f"Updated {path}" + (f" (backup: {backup})" if backup else "")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--knowledge-dir", type=Path, default=Path.home() / ".config" / "engineering-knowledge",
                        help="Global knowledge directory (default: ~/.config/engineering-knowledge)")
    parser.add_argument("--opencode-config-dir", type=Path, default=Path.home() / ".config" / "opencode",
                        help="OpenCode user config directory (default: ~/.config/opencode)")
    parser.add_argument("--dry-run", action="store_true", help="Show actions without changing files")
    args = parser.parse_args()

    template_root = Path(__file__).resolve().parents[1]
    seed = template_root / "global-knowledge-seed"
    destination = args.knowledge_dir.expanduser().resolve()
    config_dir = args.opencode_config_dir.expanduser().resolve()
    global_agents = config_dir / "AGENTS.md"

    print(f"Knowledge directory: {destination}")
    if not seed.is_dir():
        raise SystemExit(f"Seed directory not found: {seed}")

    if args.dry_run:
        print("Would create missing knowledge directories/files only; existing files are preserved.")
    else:
        destination.mkdir(parents=True, exist_ok=True)

    # Copy missing files only. Existing content is deliberately never overwritten.
    for source in sorted(seed.rglob("*")):
        relative = source.relative_to(seed)
        target = destination / relative
        if source.is_dir():
            if not args.dry_run:
                target.mkdir(parents=True, exist_ok=True)
        elif not target.exists():
            if args.dry_run:
                print(f"Would copy {relative}")
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, target)
                print(f"Created {target}")

    block = MANAGED_BLOCK.format(knowledge_path=str(destination).replace("\\", "/"))
    print(update_managed_block(global_agents, block, args.dry_run))
    print("\nNext: set the same path in this project's opencode.jsonc references.engineering-knowledge.path if you changed the default.")
    print("If OpenCode is already running, start a new session to load the global guidance.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
