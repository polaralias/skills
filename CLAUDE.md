# Claude Code Instructions

@AGENTS.md

Before taking task actions, apply the core block under `Portable Skill Invocation Contract` in `README.md` and the family block for each type of work in scope. Inspect the linked catalogue or indexed `SKILL.md` frontmatter to choose skills; do not treat this file as a replacement skill catalogue.

An explicit skill name, documented acronym, or clear match to an installed skill's description requires invocation. Read the selected `SKILL.md` completely and follow its workflow, validation, announcement, and final-response requirements without waiting for the user to invoke it manually.

For material repository engineering, select the [EWF plugin skill](plugins/ewf/README.md) for the requested outcome. Use `ewf-comprehension` for read-only explanations of repository code, behaviour or diffs. Follow applicable repository guidance and declared tools. Select the independent `rke` or `repo-task-lifecycle` capability when the repository or user calls for it. `repo-setup` remains the bootstrap skill.

The EWF and RKE adapter packages here are synchronized catalogue mirrors of [polaralias/rke](https://github.com/polaralias/rke), pinned by their `RKE_SOURCE.json` manifests. Update their canonical sources first and use the source repository's mirror tooling; see [README.md](README.md#install-with-the-skills-cli) for Skills CLI installation.
