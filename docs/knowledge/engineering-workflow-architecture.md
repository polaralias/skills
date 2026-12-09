---
type: Architecture Concept
title: Polaralias engineering workflow architecture
description: Describes the EWF plugin, its engineering methods and the ownership of durable execution records.
timestamp: 2026-12-08T19:27:22+00:00
authority: canonical
verification: untested
owner: polaralias
tags:
  - engineering-workflow
  - repository-context
  - okf
navigation:
  role: foundational
  order: 10
---

# Polaralias engineering workflow architecture

[Engineering Workflow](../../plugins/ewf/README.md) packages independently callable engineering skills.

Install EWF through the repository marketplace.

## Engineering methods

Select the EWF skill that matches the requested outcome. Each skill carries the repository-context and authority rules and refers to shared specialist guidance where needed. Historical packages remain in the archive.

- [Comprehension](../../plugins/ewf/skills/ewf-comprehension/SKILL.md) reconstructs a causal code or change explanation from source, callers, state, effects, removals and evidence. Read-only explanation needs no lifecycle activation, receipt or task record.
- [Dissection](../../plugins/ewf/skills/ewf-dissection/SKILL.md) makes an inherited repository legible, distinguishes source from packaged runtime support, classifies mismatches and establishes only the justified documentation foundation.
- [Clarification](../../plugins/ewf/skills/ewf-clarification/SKILL.md) resolves consequential user intent that repository evidence cannot settle. Questions are coherent and grounded in scenarios rather than delegating discoverable repository facts to the user.
- [Design](../../plugins/ewf/skills/ewf-design/SKILL.md) turns accepted truth into behavioural contracts, scenarios, acceptance and implementation-ready packages. [Delivery](../../plugins/ewf/skills/ewf-delivery/SKILL.md) implements and verifies the bounded contract. Experiments preserve their falsifier and revisit assumptions when evidence defeats the design.
- [Design Review](../../plugins/ewf/skills/ewf-design-review/SKILL.md) challenges briefs and plans and resolves findings. [Design Drift](../../plugins/ewf/skills/ewf-design-drift/SKILL.md) compares an approved design with an implementation baseline. [Change Review](../../plugins/ewf/skills/ewf-change-review/SKILL.md) reports actionable code defects.
- [Knowledge](../../plugins/ewf/skills/ewf-knowledge/SKILL.md) owns deliberately authored durable truth, reading order, owned domain definitions, decisions and promotion. A current hash, generated index or retrieved passage cannot establish semantic correctness.
- [Task lifecycle](../../plugins/ewf/references/execution-records.md) chooses proportionate durable execution tracking. Independent OKF Tasks owns its schema, CLI, Workstreams, effort, Tracker Profiles and provider bindings. The [RTL package](../../plugins/engineering/skills/repo-task-lifecycle/SKILL.md) supplies its adopted execution capability without becoming an orchestration peer.
- [Alignment](../../plugins/ewf/skills/ewf-alignment/SKILL.md) reconciles provisional execution truth, knowledge promotion, final task acceptance, validation and explanation. Missing lanes remain explicit no-ops instead of being manufactured to satisfy closure.
- [Handoff](../../plugins/ewf/skills/ewf-handoff/SKILL.md) preserves a bounded current continuation account; [pickup](../../plugins/ewf/skills/ewf-pickup/SKILL.md) verifies it against current evidence before acting.
- [Coordination](../../plugins/ewf/skills/ewf-coordination/SKILL.md) separates ownership, dependency and integration evidence for justified parallel work. [Publication](../../plugins/ewf/skills/ewf-publication/SKILL.md) assesses readiness separately from authority to publish.

The [reference map](../../plugins/ewf/README.md#choose-a-skill) provides current method navigation. The plugin guide maps retired route names to their current skills. [Repo Setup](../../plugins/engineering/skills/repo-setup/SKILL.md) remains the separate repository-bootstrap capability. Standalone TPW stays archived; design and delivery still own the acceptance coverage they actually need.

## Project integration

For work spanning repositories, [Coordination](../../plugins/ewf/skills/ewf-coordination/SKILL.md) identifies an owner for shared findings. Each repository keeps its own execution records and canonical knowledge.

## Many-to-many task contribution ownership

RTL 6.4 adopts the independent OKF Tasks 0.2 contract. Remote identity remains `(system, host, kind, id)`; uniqueness applies to the local Task and remote pair. Explicit contribution relationships allow several independent local Tasks to publish one combined progress section to a shared remote record, and one local Task may contribute to several records in one profile. Local scope, acceptance and lifecycle remain independent; the shared remote status stays manual. References observe without writing, while existing bindings retain mirror semantics until explicitly converted.

The producer owns relationship selection, duplicate-edge and competing-writer checks, managed-section ownership, pending/successful reconciliation and exact-payload egress/read-back. Source Task bindings own membership; the shared JSON state is reconciliation evidence, not another task database. EWF continues to own clarification, design and deliberately authored knowledge. These provider connections grant no execution or publication authority. The [integration contract](../../plugins/engineering/skills/repo-task-lifecycle/references/task-record-contract.md) and [pinned producer specification](../../plugins/engineering/skills/repo-task-lifecycle/SPEC.md) define the detailed boundary.

## Verification

Package tests check the catalogue and bundled references. Evaluating engineering judgement requires observing the skills on representative tasks.

## Reading order

- [Documentation map](documentation-map.md) explains repository knowledge and producer boundaries.
- [Complete Markdown inventory](documentation-inventory.md) classifies maintained surfaces.
- [Repository visualization](repository-visualization.md) explains derived navigation.
