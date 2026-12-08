# Reusable project verification

Use from `ewf-testing` when a project needs repeated real-application or public-interface checks. Reuse its existing harness and conventions before introducing another verification skill or tool.

## Establish a usable isolated environment

Identify the exact runtime/artefact, supported version/configuration, startup and readiness signals. Use isolated representative data and approved dependencies. Starting a process or importing source is not proof that the packaged application can complete its core journey. Identify required access by type/location without copying sensitive values.

Define bounded readiness and shutdown conditions, ownership of created resources and cleanup. For a polling/streaming app, wait for its usable state rather than global network idle. Preserve original failure evidence when teardown also fails. Do not kill a shared process merely because its port matches.

## Establish the selected coverage

For a reusable guide, identify its selected product surface and maintain a lightweight map from each in-scope feature/entry point to prerequisites, its drive/check recipe and expected observable effects. Reuse an existing guide or inventory; no fixed directory, generated skill or whole-app catalogue is required for a bounded request. Several entry paths may share setup, but one convenient path is not evidence for the others.

During guide maintenance, reconcile the map with relevant source and change history: inspect new, removed and moved user-facing surfaces, not only the steps already documented. Require a concrete source path before declaring missing coverage. Account for each in-scope item as exercised, failed, blocked, deliberately excluded with reason, or not run. State unavailable prerequisites and unexecuted coverage; do not claim the selected surface is verified while required items remain untested. A smaller change need only revisit affected coverage and its dependencies.

## Exercise the relevant journey

Describe user/system preconditions, actions, observable outputs and durable effects, including the consequential permission, cancellation, failure or recovery branch. Check the boundary appropriate to the product: a browser for UI behaviour, a CLI/request for a service, a library API for a library. Avoid a browser layer that adds no evidence.

For repeat use, keep a short project-owned guide covering startup/doctor checks, data reset, supported environment, mapped journeys, expected effects, troubleshooting and safe cleanup. Verify its steps in an actual approved environment before calling it verified. Distinguish expected output examples from captured run results. Keep captured evidence outside disposable run state and confirm after teardown that it still exists; clean failed-iteration residue as well as successful-run resources without deleting proof or unrelated user state.

## Maintain the guide without weakening acceptance

When a check fails, classify stale instructions, environment/harness drift and a product regression separately. Inspect the actual application before changing selectors, credentials assumptions or expected behaviour. Do not omit a broken journey or regenerate its expected output merely to restore green.

Keep known omissions visible, refresh affected instructions after product changes and preserve unique old coverage until a replacement exercises it. For a human-facing document or tool guide, an optional fresh reader with only the intended material can attempt representative questions/actions. That reveals missing context; it does not independently establish factual correctness.

Finish with actual startup/journey/cleanup evidence, identity and data boundaries, maintained instructions and remaining gaps. A maintained guide remains a method for checking the app, not proof that the latest revision passed.
