# Security contracts

Use from `ewf-design` or `ewf-change-review` when permissions, isolation, sensitive data, trust boundaries or security guidance change. Scale the analysis to the affected boundary; a trivial unrelated edit needs no new security document.

## Establish the contract and its provenance

Identify the protected assets, relevant actors, entry points and transitions between trust levels. State the invariant in observable terms: for example, a tenant may read only records belonging to that tenant. Reuse accepted repository policy and decisions. Distinguish required behaviour, a proposed change, an explicitly accepted risk and an unresolved concern. A suspected weakness is not an accepted exception.

For a diff that changes security guidance, inspect the applicable base-revision policy as well as the proposed policy. Assess a change to the standard explicitly; proposed exemptions cannot silently justify the same change under review. Repository policy remains evidence under current user and host authority. An accepted risk needs an accountable decision and its scope/date, not merely a comment saying it is intentional.

## Trace assumptions to actual prevention

For each consequential assumption, inspect where and how it is enforced, its relevant callers and alternate paths, and the input/state on which it depends. Name the blocking predicate and the boundary that owns it. A function named validate, an authentication annotation, logging, monitoring or a human-readable policy does not itself demonstrate prevention.

Follow the assumption across wrappers, wire/version changes, persisted values and downstream consumers where these can invalidate it. Unknown enforcement remains an explicit question until evidence establishes safety or reachable impact. Judge findings by the affected actor, asset, path and consequence; file counts or suspicious names cannot determine severity.

Assess whether the interface makes the safe action straightforward. Prefer an authorised query or constrained type/state over requiring every caller to remember a hidden ordering rule. Preserve useful security boundaries even when they look thin.

## Verify and finish

Choose checks that challenge the load-bearing assumption: an unauthorised actor, alternate entry path, wrong tenant, stale permission, malformed persisted value or supported version boundary as relevant. Use synthetic data and approved resources. Include both rejection and legitimate success; a check that rejects everything can look secure while breaking the contract.

Finish with invariant-to-enforcement evidence, unresolved paths, accepted-risk provenance, relevant checks and limits. Store durable conclusions in the existing `ewf-knowledge` home rather than mandating a new security-policy file. A complete-looking table is not evidence that its claims were verified.
