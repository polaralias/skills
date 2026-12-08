# Engineering Workflow (EWF)

EWF is a skills-only plugin for repository engineering. Open the project in Codex and install **Engineering Workflow** from the repository’s **Polaralias Skills** marketplace. The repository marketplace resolves the plugin from `plugins/ewf`. Codex qualifies skill names with the plugin namespace, for example `ewf:ewf-comprehension`.

If the marketplace is missing in Codex, run these commands from the repository root:

```sh
codex plugin marketplace add .
codex plugin add ewf@polaralias-skills
```

## Choose a skill

Ask `ewf-help` for one next skill and its reason, or request the full catalogue with examples. Share relevant material if you want it to reassess.

| Method | Plugin skill | Outcome |
| --- | --- | --- |
| [help](skills/ewf-help/SKILL.md) | `ewf-help` | List the skills and recommend what to use next. |
| [comprehension](skills/ewf-comprehension/SKILL.md) | `ewf-comprehension` | Reconstruct the causal path and distinguish inspected code from executed evidence. |
| [dissection](skills/ewf-dissection/SKILL.md) | `ewf-dissection` | Map an unfamiliar repo and verify how it runs. |
| [clarification](skills/ewf-clarification/SKILL.md) | `ewf-clarification` | Use evidence and concrete scenarios to settle consequential choices. |
| [design](skills/ewf-design/SKILL.md) | `ewf-design` | Design verifiable behaviour and implementation slices. |
| [design review](skills/ewf-design-review/SKILL.md) | `ewf-design-review` | Challenge a brief or design and resolve existing findings. |
| [design drift](skills/ewf-design-drift/SKILL.md) | `ewf-design-drift` | Compare an approved design with the implementation. |
| [architecture](skills/ewf-architecture/SKILL.md) | `ewf-architecture` | Compare alternatives against the same constraints and recommend a design. |
| [delivery](skills/ewf-delivery/SKILL.md) | `ewf-delivery` | Deliver the change with proportionate verification and documentation-impact review. |
| [diagnosis](skills/ewf-diagnosis/SKILL.md) | `ewf-diagnosis` | Isolate the cause through reproductions and discriminating observations. |
| [testing](skills/ewf-testing/SKILL.md) | `ewf-testing` | Choose checks that can distinguish the intended behaviour from a regression. |
| [change-review](skills/ewf-change-review/SKILL.md) | `ewf-change-review` | Trace findings to changed behaviour, callers, and evidence. |
| [knowledge](skills/ewf-knowledge/SKILL.md) | `ewf-knowledge` | Update canonical docs, decisions, and reading order. |
| [alignment](skills/ewf-alignment/SKILL.md) | `ewf-alignment` | Check what is still open before closing a change. |
| [handoff](skills/ewf-handoff/SKILL.md) | `ewf-handoff` | Save unfinished work for another session. |
| [pickup](skills/ewf-pickup/SKILL.md) | `ewf-pickup` | Resume work from a verified handoff. |
| [coordination](skills/ewf-coordination/SKILL.md) | `ewf-coordination` | Coordinate branches, worktrees, and integration. |
| [publication](skills/ewf-publication/SKILL.md) | `ewf-publication` | Check release readiness or publish accepted tracker work. |
| [workflow-improvement](skills/ewf-workflow-improvement/SKILL.md) | `ewf-workflow-improvement` | Review agent sessions and fix recurring process failures. |

The former `engineering-workflow` skill is retired in this catalogue. Use the route for the outcome you need. When a request requires several outcomes, carry the accepted scope, evidence, decisions and open obligations between the relevant skills. Follow the user’s requested order and pause only dependent work when a consequential choice is open.

Former `tasks` / `task-lifecycle` requests follow [execution-record guidance](references/execution-records.md) and the repository’s task provider. The separate `repo-task-lifecycle` skill owns OKF Tasks. Legacy RCC, RDS, QTK, DDD, RSA, LHO, LPK, WTC and RPF names correspond to comprehension, dissection, clarification, design, alignment, handoff, pickup, coordination and publication. Historical repository knowledge engineering routes to `ewf-knowledge`. Use `repo-setup` for initial repository bootstrap.

## Review a design or change

Use Design Review for a proposed design or an existing design review report. The skill supplies its own reviewer instructions and can run a fresh pass when the host supports independent subagents. To review a revision independently after agreed fixes, request that second pass explicitly. For a design that has already been implemented, Design Drift compares the approved document with the code. Change Review finds defects in the diff, and Comprehension explains what actually shipped.

## Configure EWF for a project

Use the consuming project’s `AGENTS.md`, `CLAUDE.md`, or an engineering guide they point to. For a plain Markdown project, an example is:

> Use `docs/index.md` to find the owning documentation. Update affected durable claims in the same material change and update the index when the reading path changes. Use the test commands in the contributing guide.

A project that already uses a glossary can direct agents there during terminology work. A project that uses OKF Tasks can require `repo-task-lifecycle` when creating or maintaining those execution records. Tool presence does not select a provider.

## Engineering procedures

The shared references supply conditional depth for recovery, measurement, test effectiveness, maintained application verification, formal models, agent-facing interfaces, defensive review, frontend quality and instruction improvement. They travel with the plugin. The October adoption preserves those procedures alongside evidence-first clarification, focused experiments, historical decision provenance and verified handoffs. Domain language lives with the project’s owning documentation and reading order.

Package and distribute the complete `plugins/ewf` directory so the skill links can reach their shared references.
