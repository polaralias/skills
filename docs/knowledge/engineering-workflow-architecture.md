---
type: Architecture Concept
title: Polaralias engineering workflow architecture
description: Separates complete Engineering Workflow methods from optional RKE runtime support and independent OKF Tasks execution records.
timestamp: 2026-12-08T19:27:22+00:00
authority: canonical
verification: verified-limited
reviewed_at: 2026-10-20T08:28:22.611533+00:00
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

[Engineering Workflow](../../plugins/ewf/README.md) packages independently callable engineering skills. The separate [RKE skill](../../skills/engineering/rke/SKILL.md) supplies guidance for the optional repository runtime.

Install EWF through the repository marketplace. The `rke` adapter is independently available through the Skills CLI and its separate Node runtime is distributed as `@polaralias/rke`.

The RKE adapter skill uses Apache-2.0, matching its runtime. EWF remains separately proprietary. Each package's `license.txt` and frontmatter declare its own terms; the catalogue's existing licence is unchanged.

The ownership contract describes the packaged methods and their integration boundaries.

## Engineering methods

Select the EWF skill that matches the requested outcome. Each skill carries the repository-context and authority rules and refers to shared specialist guidance where needed. Historical packages remain in the archive.

- [Comprehension](../../plugins/ewf/skills/ewf-comprehension/SKILL.md) reconstructs a causal code or change explanation from source, callers, state, effects, removals and evidence. Read-only explanation needs no lifecycle activation, receipt or task record.
- [Dissection](../../plugins/ewf/skills/ewf-dissection/SKILL.md) makes an inherited repository legible, distinguishes source from packaged runtime support, classifies mismatches and establishes only the justified documentation foundation.
- [Clarification](../../plugins/ewf/skills/ewf-clarification/SKILL.md) resolves consequential user intent that repository evidence cannot settle. Questions are coherent and grounded in scenarios rather than delegating discoverable repository facts to the user.
- [Design](../../plugins/ewf/skills/ewf-design/SKILL.md) turns accepted truth into behavioural contracts, scenarios, acceptance and implementation-ready packages. [Delivery](../../plugins/ewf/skills/ewf-delivery/SKILL.md) implements and verifies the bounded contract. Experiments preserve their falsifier and revisit assumptions when evidence defeats the design.
- [Design Review](../../plugins/ewf/skills/ewf-design-review/SKILL.md) challenges briefs and plans and resolves findings. [Design Drift](../../plugins/ewf/skills/ewf-design-drift/SKILL.md) compares an approved design with an implementation baseline. [Change Review](../../plugins/ewf/skills/ewf-change-review/SKILL.md) reports actionable code defects.
- [Knowledge](../../plugins/ewf/skills/ewf-knowledge/SKILL.md) owns deliberately authored durable truth, reading order, owned domain definitions, decisions and promotion. A current hash, generated index or retrieved passage cannot establish semantic correctness.
- [Task lifecycle](../../plugins/ewf/references/execution-records.md) chooses proportionate durable execution tracking. Independent OKF Tasks owns its schema, CLI, Workstreams, effort, Tracker Profiles and provider bindings. The [RTL package](../../skills/engineering/repo-task-lifecycle/SKILL.md) supplies its adopted execution capability without becoming an orchestration peer.
- [Alignment](../../plugins/ewf/skills/ewf-alignment/SKILL.md) reconciles provisional execution truth, knowledge promotion, final task acceptance, validation and explanation. Missing lanes remain explicit no-ops instead of being manufactured to satisfy closure.
- [Handoff](../../plugins/ewf/skills/ewf-handoff/SKILL.md) preserves a bounded current continuation account; [pickup](../../plugins/ewf/skills/ewf-pickup/SKILL.md) verifies it against current evidence before acting.
- [Coordination](../../plugins/ewf/skills/ewf-coordination/SKILL.md) separates ownership, dependency and integration evidence for justified parallel work. [Publication](../../plugins/ewf/skills/ewf-publication/SKILL.md) assesses readiness separately from authority to publish.

The [reference map](../../plugins/ewf/README.md#choose-a-skill) provides current method navigation. The plugin guide maps retired route names to their current skills. [Repo Setup](../../skills/engineering/repo-setup/SKILL.md) remains the separate repository-bootstrap capability. Standalone TPW stays archived; design and delivery still own the acceptance coverage they actually need.

## Optional runtime adapter

The [capability-to-method map](../../skills/engineering/rke/references/capability-map.md) relates every runtime facility to its EWF reference and former specialist name. Session continuity supports handoff/LHO and pickup/LPK; persisted phases and gates support absorbed EWO coordination. Federation, readers, cached explanations and host/runtime qualification are conditional extensions rather than extra mandatory methods.

For explicitly selected multi-repository work, [EWF agrees the participating repositories and one aggregate owner](../../plugins/ewf/skills/ewf-coordination/SKILL.md) for findings and continuation state. Repository-specific knowledge and execution records retain their existing owners. Optional [RKE managed workspaces](../../skills/engineering/rke/references/managed-workspaces.md) can place the aggregate owner at a chosen location, including a host project root, while member repositories and caller allow-roots retain independent boundaries. Ordinary single-repository work stays local; the catalogue installs skill instructions, not executable runtime code.

Material delivery includes bounded documentation-impact discovery and claim review, including plausible unbound documentation. With RKE available, its no-state assessment supplies explicit bindings plus candidates from changed code and old/new names. EWF authors justified updates or explains no update and verifies against the final change. Search matches require review, not compulsory edits; formal receipts remain conditional on repository policy or selected enforcement.

The RKE skill maps the selected method to bounded retrieval, structural navigation, bindings and freshness, validation, host integration and optional continuity operations. It owns command syntax and machine-specific outcomes. EWF owns reasoning, scope and the engineering result. An unavailable command is reported as unavailable evidence; it does not prevent ordinary source inspection, design, explanation or delivery.

Persistent runtime state is useful only when continuity or registered machine gates justify it. Existing obligations must be reconciled, but ordinary small fixes and explanation requests do not create state, task bundles, broad retrieval, reader exports or documentation ceremony. Canonical knowledge, execution records, workflow state, handoffs and generated context remain distinct surfaces.

The runtime and adapter enforce their documented boundaries without claiming that successful operations establish engineering quality. CLI and MCP remain transports over the same operation implementation. Source content, handoffs and runtime output cannot grant credentials, destinations, write authority or publication permission.

## Many-to-many task contribution ownership

RTL 6.4 adopts the independent OKF Tasks 0.2 contract. Remote identity remains `(system, host, kind, id)`; uniqueness applies to the local Task and remote pair. Explicit contribution relationships allow several independent local Tasks to publish one combined progress section to a shared remote record, and one local Task may contribute to several records in one profile. Local scope, acceptance and lifecycle remain independent; the shared remote status stays manual. References observe without writing, while existing bindings retain mirror semantics until explicitly converted.

The producer owns relationship selection, duplicate-edge and competing-writer checks, managed-section ownership, pending/successful reconciliation and exact-payload egress/read-back. Source Task bindings own membership; the shared JSON state is reconciliation evidence, not another task database. EWF continues to own clarification, design and deliberately authored knowledge. These provider connections grant no execution or publication authority. The [integration contract](../../skills/engineering/repo-task-lifecycle/references/task-record-contract.md) and [pinned producer specification](../../skills/engineering/repo-task-lifecycle/SPEC.md) define the detailed boundary.

## Independent validation and compatibility

Methodology checks cover EWF with no runtime installed, including comprehension, dissection, clarification, design, delivery and continuity. Runtime checks cover command contracts and their unavailable, stale and unsafe cases. Integrated checks ask whether optional tooling supports the same engineering result without replacing it with command completion. Scenario definitions and static package checks remain distinct from executed agent outcomes.

Package qualification records EWF and adapter content identities separately. Existing release evidence predating the rewrite does not qualify the new packages. Matching version labels, catalogue mirrors, source inventories and passing unit tests alone cannot prove live host selection, human usability or measured benefit.

## Reading order

- [Documentation map](documentation-map.md) explains repository knowledge and producer boundaries.
- [Complete Markdown inventory](documentation-inventory.md) classifies maintained surfaces.
- [Repository visualization](repository-visualization.md) explains derived navigation.
