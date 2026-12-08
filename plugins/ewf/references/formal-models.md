# Bounded formal models

Use from `ewf-design`, `ewf-architecture` or `ewf-testing` when a consequential state, concurrency or recovery question cannot be answered adequately by ordinary examples. A formal model is optional, scoped research; it does not authorise installing tools or expanding a plan-only request into execution.

State the invariant or liveness question, actors, state variables, transitions, failure/interleaving assumptions and bounds. Model the smallest behaviour that could refute the design. Distinguish safety from progress: never duplicating an effect and eventually completing it are separate claims.

Map each model variable and transition to concrete implementation state, entry points and ownership. Account for persisted/wire representations, retries, atomic boundaries and relevant unmodelled behaviour. A proof of an idealised protocol does not establish that the code implements it. Prefer simpler ownership, state partitioning or a smaller interface when these eliminate the hazard more directly.

Run the selected check only within established authority and resource bounds. Inspect a counterexample as a causal sequence, minimise it, and determine whether it reveals a model error, missing assumption or real design defect. Where meaningful, show that a deliberate invariant violation is detectable. An unused property or unreachable bad state can produce a vacuous pass.

Finish with model/code correspondence, checked property, actual tool/version, bounds, explored assumptions, result/counterexample and exclusions. Carry accepted conclusions into their existing decision/contract and implementation tests. Changes to relevant code or assumptions require reassessing correspondence; a previous model result cannot certify the current system.

## Maintain a check that must survive the experiment

For a check intended for repeated use, retain its property, covered files/functions and state writers, runnable command/tool identity, bounds/assumptions, and the source revision or content identity last verified for correspondence. Use the existing project-owned verification or decision home; a one-off experiment need not create a permanent verification system. An existing model without a trustworthy correspondence baseline needs that baseline reconstructed and its uncertainty reported, not an invented last-verified revision.

On maintenance, read the check and its coverage record, preserve its existing result, and compare relevant code/assumption changes since the correspondence baseline. Follow moved/split code and new entry points that write protected state, not just the old filenames. Classify changes as no effect on the model, model drift, an authoritatively accepted contract change, a possible product defect, or blocked. A passing unchanged model cannot settle that classification.

Update a model to describe current code before judging the new result. Preserve accepted properties and bounds unless independent authority/evidence changes them; explain any reduced coverage. Rerun the scoped check, inspect counterexamples against real transitions and exercise a representative sensitivity control where meaningful. Report drift separately from a product defect. Advance the correspondence identity only for coverage actually re-established; blocked or unreviewed checks retain their prior identity and outstanding obligation. Recheck the recorded command as a future operator would. A verification-maintenance request does not itself authorise product repairs.
