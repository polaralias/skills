# Agent-facing interfaces

Use from `ewf-design` or `ewf-architecture` when creating tools, command schemas or structured outputs that an agent must select and use. This method does not change execution permissions or implement a runtime.

Describe each operation by observable purpose, trigger, constrained inputs, output shape, side effects and failure/recovery behaviour. Make overlapping operations distinguishable. Tool annotations and descriptions are hints; actual access controls, schema validation and resource boundaries must enforce authority.

Preserve read/write boundaries when combining steps. A convenient workflow operation must not silently turn a lookup request into creation or publication. Make consequential effects, target identities, idempotency/retry semantics and partial completion explicit. Scope filesystem roots, credentials, network destinations and persistence through the implementation rather than trusting a prompt's requested destination.

Provide stable identifiers, bounded returns/paging, useful continuation information and structured errors that distinguish invalid input, missing data, forbidden access, rate limiting and system failure. Expose safe actionable recovery without leaking internals or secrets. Truncation must be observable, not silently interpreted as exhaustive absence.

Test representative real tasks through the actual client: discovery, valid selection, near-miss requests, schema errors, empty versus failed reads, paging, retry, cancellation and authorised writes where supported. Build success and read-only trivia questions do not establish mutation safety or usability. Grade actual calls and resulting effects, including forbidden intermediate actions.

Compare interface granularity empirically where consequential. Neither many tiny operations nor one all-purpose workflow is universally best. Finish with client/runtime identity, exercised scenarios, actual results, recoverability, side-effect boundaries and unresolved gaps. Keep runtime-specific syntax and implementation with the runtime's owner.
