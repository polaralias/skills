# Repository Knowledge Engineering terminology

Use when establishing a repository's knowledge architecture, interpreting an EWF method, or resolving overloaded names. Repository knowledge engineering means the deliberate design and maintenance of repository knowledge so contributors can understand, change and continue the project from durable, findable evidence. These are methodology concepts, independent of any software implementation.

Keep the project's established domain language. This reference defines the method's vocabulary; it is not a requirement to create every named file, rename existing artefacts or insert this glossary into every project.

## Core methods

| Method | Meaning and boundary | Owning reference |
| --- | --- | --- |
| Comprehension | Explain a bounded implementation/change and its causal path; distinguish inspected behaviour from executed proof. | `ewf-comprehension` |
| Dissection | Establish how an inherited or unclear repository actually works, including source/public paths, support limits and initial knowledge needs. | `ewf-dissection` |
| Clarification | Resolve consequential ambiguity in vocabulary, intent or contracts using facts and owner decisions. Implementation alone cannot settle desired permission. | `ewf-clarification` |
| Design | Translate resolved outcomes into behaviour, invariants, scenarios, acceptance and implementation-ready packages. | `ewf-design` |
| Delivery | Implement and verify an authorised bounded outcome while preserving established constraints. | `ewf-delivery` |
| Knowledge | Engineer the documentation/evidence system through foundation, capture, alignment, analysis, tranche completion and streamlining. | `ewf-knowledge` |
| Task lifecycle | Maintain durable execution outcomes, dependencies, effort and evidence without making task status the source of product truth. | [Task lifecycle](../references/execution-records.md) |
| Alignment | Reconcile the material slice's task state, durable knowledge and independent validation before a completion claim. Knowledge alignment is its documentation concern, not a second task ledger. | `ewf-alignment` |
| Handoff | Preserve restart-critical verified state, open obligations and a next action for a fresh operator. | `ewf-handoff` |
| Pickup | Reconstruct current context and revalidate consequential saved claims before continuing. | `ewf-pickup` |
| Coordination | Assign justified parallel ownership/dependencies and verify integration and safe cleanup. | `ewf-coordination` |
| Publication | Assess readiness or publish an accepted outcome only within the user's established destination and authority. | `ewf-publication` |
| Diagnosis | Establish a failure and discriminate its causes before verifying a repair. | `ewf-diagnosis` |
| Testing | Exercise accepted observable behaviour using independently justified expected results. Test-first is a selected development method. | `ewf-testing` |
| Architecture | Assess responsibility, ownership and interface choices against actual callers, constraints, failure effects and migration. | `ewf-architecture` |
| Change review | Judge the actual scoped delta against acceptance, design/conventions and operational evidence. | `ewf-change-review` |
| Workflow improvement | Trace an observed failure to its smallest effective control and verify what that control establishes. | `ewf-workflow-improvement` |

A journey is a selected method or ordered sequence of methods for the user's outcome. A supporting reference supplies conditional depth within it. A phase label describes current work; it does not impose a mandatory lifecycle or establish completion.

## The knowledge architecture within a repository

| Term | Meaning |
| --- | --- |
| Knowledge architecture | The arrangement of truth owners, artefact boundaries, relationships, reading order, evidence and maintenance rules that makes repository knowledge usable. |
| Knowledge harness | The documentation and evidence system around repository truth. This term does not request test code, CI or an evaluation harness. |
| Documentation spine | The smallest useful set of durable entry points and owning documents that makes the repository legible. It grows from real reader needs, not empty templates. |
| Root reading order | The first-reading path that tells a new contributor what the project is, what is current and where authoritative answers live. |
| Canonical surface | The deliberately maintained home for a claim, definition or decision. Canonical ownership does not make a claim verified or grant execution authority. |
| Product/epic truth | End-state purpose, user outcome, scope and governing constraints for a broad capability. It precedes feature decomposition and can remain partly desired/unimplemented. |
| Feature contract | The bounded behaviour, inputs, outputs, failure/permission semantics and invariants a feature must satisfy. |
| Invariant | A property required to hold across the relevant states/actions, such as tenant isolation or no duplicate durable effects. |
| Scenario | Preconditions, action and observable expected result that pressure-test a contract, including consequential failure paths. |
| Acceptance | The authorised conditions that distinguish a satisfactory outcome. Passing an unrelated test or changing expectations cannot substitute for them. |
| Work package | A coherent delivery outcome with prerequisites, acceptance and verification; often one complete behaviour through its necessary layers. |
| Task / Workstream | Durable execution records for outcomes and related work. Terminal records remain implementation evidence; routine status belongs here rather than in canonical product prose. |
| Plan | How remaining work is intended to close a gap. A plan is not proof the behaviour exists. |
| Glossary / domain context | Stable definitions, distinctions and domain relationships. [Repository domain language](domain-language.md) defines its creation, ownership and use; this methodology glossary is a separate surface. |
| Decision record | An enduring choice, rationale, alternatives/constraints and status. Supersession preserves useful history while making the current clauses clear. |
| Support boundary / matrix | The documented capability and limitations that current evidence supports, separated from targets and proposals. |
| Evidence record | A dated observation with concrete source/test/environment provenance and coverage limits. Preserve it when later behaviour changes. |
| Derived / generated view | A reproducible projection, inventory, summary or visualisation owned by a producer. It does not independently own product truth. |
| Promotion | Moving a verified durable conclusion or accepted decision from a temporary/evidence/plan surface into its canonical home, retaining meaningful provenance. |
| Tranche | A bounded slice of work whose outcomes, knowledge impact and remaining obligations can be reconciled honestly. |
| Streamline | Consolidate settled knowledge, improve current reading paths and disposition affected sources without losing unique evidence or rationale. |
| Knowledge links | References that help readers move among authoritative documents, implementation and relevant evidence. |
| Producer boundary | The ownership of authored versus generated artefacts. Modify a producer's output through its owning process rather than silently creating competing truth. |
| Navigation prominence | Where a reader encounters a concept. It is separate from authority, task urgency and semantic dependency. |

## Truth, evidence and change

Distinguish these states in ordinary prose, using the repository's adopted metadata where appropriate:

- **Desired state:** accepted or proposed outcome that may not yet exist.
- **Observed state:** what a specific inspection or execution showed, at its stated boundary and time.
- **Verified working / verified limited:** relevant executed evidence supports the claim within explicit limits.
- **Known broken / untested:** a demonstrated failure or missing validation remains visible.
- **Remaining gap:** the difference between required outcome and current supported behaviour.
- **Implementation drift:** current implementation and the accepted contract disagree.
- **Knowledge drift:** a claim, plan, support boundary or reading path no longer matches its owning decision/evidence.
- **Evidence strength:** what supports a claim and what that evidence cannot establish.

A newer timestamp is not automatically stronger truth. A hash establishes byte identity, formatting establishes conformance, and a generated relationship establishes navigation; none alone establishes factual correctness. Comprehension's evidence classes distinguish runtime/test verification, code support, contract-only requirements and unknowns.

Foundation chooses homes and reading order. Capture promotes newly resolved knowledge. Alignment reconciles changed truth. Analysis compares existing artefacts for contradictions. Tranche completion retires completed planning language and narrows debt. Streamline removes competing current answers while retaining unique history. See `ewf-knowledge` for actions and completion criteria.

After promotion, relevant sources receive retain, merge, archive or delete dispositions within authority. A conclusion remains discoverable from tracked repository knowledge even if a local handoff disappears. Unresolved intent returns to clarification rather than being normalised into a confident canonical statement.
