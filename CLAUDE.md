# Claude Code Instructions

@AGENTS.md

Before taking task actions, apply the core block under `Portable Skill Invocation Contract` in `README.md` and the family block for each type of work in scope. Inspect the linked catalogue or indexed `SKILL.md` frontmatter to choose skills; do not treat this file as a replacement skill catalogue.

An explicit skill name, documented acronym, or clear match to an installed skill's description requires invocation. Read the selected `SKILL.md` completely and follow its workflow, validation, announcement, and final-response requirements without waiting for the user to invoke it manually.

For material repository engineering, select the [EWF plugin skill](plugins/ewf/README.md) for the requested outcome. Use `ewf-comprehension` for read-only explanations of repository code, behaviour or diffs. Follow applicable repository guidance and declared tools. Select `repo-task-lifecycle` when the repository or user calls for it. `repo-setup` remains the bootstrap skill.

Maintain EWF in `plugins/ewf` and package its shared references with the skills.
