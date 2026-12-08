# Repository domain language

Use through `ewf-clarification` when meanings or relationships are being resolved, and through `ewf-knowledge` when capturing durable domain definitions. This is the repository's domain model, distinct from EWF's own [method terminology](terminology.md).

## Select the domain and its knowledge home

Identify the domain relevant to the user's task, its existing definitions and any repository reading guide. Read the relevant sections before proposing domain names, interfaces or tests. Use scoped reading for a large glossary; missing domain documentation does not block an otherwise clear correction or justify creating empty files.

Start from the repository instructions and its established reading order. Use the owning topic document or the existing shared reference where readers already look for the concept. When a durable definition has no home, add it with the relevant behaviour or create a focused topic document if justified. Link it from the reading order when needed. For an authorised new documentation foundation, put the reading order in a small index and point to it from the project instructions. Where different contexts use a term differently, record each meaning with its owner and link the boundary. A repository that already uses a glossary can keep using it.

## Resolve meaning before recording it

Compare the user's language, current definitions, accepted contracts and relevant implementation. Challenge an overloaded term with a concrete distinction and representative edge cases. Code can show actual usage but cannot settle desired product meaning. A conflict with an accepted definition is a decision to surface, not a reason to silently overwrite it.

For each resolved concept, capture only useful fields:

- Preferred term, concise definition and the domain/context it belongs to.
- Discouraged aliases and exceptions where external systems or another context legitimately use them.
- Meaningful relationships, including ownership, identity, cardinality or lifecycle distinctions where they affect behaviour.
- Resolved ambiguities and their rationale; keep still-open questions visibly open.

For example, a data-publishing project may distinguish a Dataset's continuing identity from a Release containing one published version. Whether a release may belong to several datasets is a domain choice to resolve, not a technical assumption to insert. A file containing those two words without their identity/relationship distinction is not yet a useful domain model.

Use one clear home for each definition. Link across contexts and describe translations at their boundary rather than forcing differently scoped concepts into one universal meaning. Renaming a domain term does not itself authorise changing public APIs, stored values or external systems.

## Keep the surrounding knowledge architecture coherent

Link resolved vocabulary from the affected contracts and decisions. Put required behaviour and constraints in contracts, enduring alternatives/trade-offs in decisions, remaining work in plans/tasks, and observations in evidence records. Keep implementation sketches, interview transcripts and execution status in their owning records.

Update durable resolved language in the same slice rather than leave it only in chat. Follow `ewf-knowledge` for ownership, adopted metadata and meaningful relationship requirements. In a read-only or plan-only request, return the proposed definitions and owning locations without writing them.

Before finishing, test representative reader questions: what does the term mean here, which aliases are misleading, what owns it, how does it relate to neighbouring concepts, and which choices remain open? Check that affected interface/test terminology uses the relevant definitions, links resolve and no unintended scope was introduced. Report settled terms, relationship changes, unresolved decisions and any actual writes separately.
