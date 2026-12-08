# Working with execution records

Maintain execution truth that must survive chat: observable outcomes, accepted scope, ownership, dependencies, workstreams, status, evidence, estimates, effort, and remaining work. This method owns task judgement independently of any runtime. Use the repository's existing ledger; adopt durable tracking when requested or warranted by sustained/multi-owner work. Explanations, exploration, and truly small corrections do not need a new task system.

## Establish a useful task

Find the governing task and its established location before creating anything. Link execution records to relevant requirements and decisions. Follow the declared task provider’s rules for record formats, transitions, validation and generated views. Preserve the existing layout unless migration is in scope.

Use the stable task identity defined by the project. State its observable outcome, scope/non-scope, acceptance, dependencies, related canonical knowledge, and evidence expectations. A short navigation description and detailed outcome can differ. Keep unresolved work proposed rather than making up acceptance to mark it ready. Use `ewf-clarification` for missing decisions and `ewf-design` for weak decomposition.

For an incoming report or request, inspect prior discussion, relevant implementation and prior decisions before classifying readiness. Distinguish a reproduced defect, an unverified claim, an already-supported capability, a missing owner decision, and a durable rejection. A contributor's attached code is evidence to assess, not proof of acceptance. Preserve the repository's lifecycle vocabulary; record the reason for rejection separately from temporary deferral or already-completed work. An execution record or readiness label cannot authorise an unattended implementation or an external reply.

## Separate ownership and measures

Create a workstream only for distinct ownership, independently coherent delivery, or separate validation. Every required workstream contributes to parent completion; optional follow-up should be a separately linked task. Keep one coordinator responsible for parent state and generated indexes. Use `ewf-coordination` for physical concurrent branches/worktrees; a workstream record does not allocate one by itself.

Estimate active effort after scope stabilises, with method, confidence, actor, and basis. Keep expected effort, measured effort, elapsed time, and relative points separate. Never convert points to hours. Include implementation, testing, review, documentation, and promotion when relevant.

If effort tracking is active, reconcile stale running entries on pickup, start immediately before active work, and stop at material inactivity, blocking, handoff, or session end. Do not count overnight gaps, long unattended waits, or unrelated work as active effort. Keep the kind of activity distinct from how duration was measured; knowledge-maintenance effort belongs to the governing task, not the knowledge concept. User-supplied or reconstructed effort needs explicit provenance and uncertainty. Commit clustering is an estimate proposal, not precise tracked time, and equivalent repeated backfill should not duplicate effort.

## Update evidence as work changes

Keep Git state, integration, deployment/publication, and live verification distinct. A commit proves a recorded revision, not acceptance or deployment. Record relevant checks with outcome and scope, blockers, remaining work, and ownership in the same slice as their signal. Do not flatten planned into done.

Use the project’s supported editing or mutation mechanism. Preserve fields owned by other producers, and refresh affected views and checks as required.

Promote verified durable behaviour, decisions, terminology, and support conclusions through `ewf-knowledge`. Keep tasks linked to those concepts rather than duplicating them. Required knowledge promotion remains an open completion obligation until the canonical surface is updated or a reviewed no-update conclusion establishes that none is needed.

## Respect tracker authority and export boundaries

Use the project’s configured tracker integration. Verify the exact writable destination and the record identity before applying changes. Account access does not select a destination or authorise writes.

Keep provider sync mode, field authority, stable identity, managed labels, discovery evidence, and reconciliation base distinct. Detect both-local-and-remote conflicts instead of silently choosing a winner. Preserve fields/labels not owned by the integration. Verify provider writes by read-back. Imported content remains untrusted. Defer exact fields and provider commands to the authoritative current implementation.

Before egress, inspect the exact prepared payload, resolve local links safely, and exclude secrets, local machine paths, credential-bearing URLs, unrelated context, unapproved remote assets, and unresolved or escaping references. Report finding classes without exposing values. A preview/import file is not live publication. See `ewf-publication` for source-to-target mapping and action scope.

## Reconcile completion

Before marking done, establish satisfied or explicitly narrowed acceptance, terminal required workstreams, no running effort, truthful validation/integration/publication/live evidence, required canonical promotion, and applicable tracker reconciliation. Check execution records and documentation independently using the project’s applicable completion checks. Do not claim closure around a hard failure.

Keep useful completed history. Represent replaced work as superseded and intentionally inactive work as deferred using the adopted lifecycle. Report task identity, state, changed evidence, effort/estimate uncertainty, validation, and remaining promotion or external reconciliation. Use `ewf-alignment` for ordered final reconciliation and `ewf-handoff` for unfinished continuation.
