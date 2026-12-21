# Synchronize environment configuration

Use this workflow for requests such as “update the environment based on code,” “regenerate the env example,” or “sync environment settings,” as well as when generating an application, changing code or requirements that affect configuration, reviewing environment settings, or preparing a local run, image build, or deployment. Codex performs the source review and file reconciliation; this reference is not an automatic static-analysis utility. Reuse an existing configuration schema or validation command where it already describes the application correctly.

## Sample files and run choices

Keep `run/.env.example` as the simple local sample. Generate the additional examples only for the selected container workflows. Preserve working sample names in existing projects.

| Workflow | Default sample for a new project | Contents |
| --- | --- | --- |
| Run from source | `run/.env.example` | Local launch, runtime inputs, and local overrides. |
| Build, publish, and deploy through OCIR | `run/.env.ocir.example` | OCIR release and registry inputs, OCI deployment target, and workload settings. |
| Build and publish to GHCR | `run/.env.ghcr-publish.example` | GHCR image, version tag, and username. Supply the publishing PAT separately. |
| Deploy an existing public GHCR image using the script | `run/.env.ghcr-deploy.example` | `OCI_IMAGE_REF`, OCI deployment target, and workload settings. This workflow uses no OCIR or publishing settings. |

Use one short comment per section, such as `# Required for OCI deployment` or `# Optional runtime overrides (defaults shown)`. Group settings so the comment states their status where possible. Add a brief per-setting note only for a condition or exception that would otherwise be unclear. Show safe defaults or commented placeholders and keep detailed explanations in `run/README.md`. Omit empty sections and settings unused by the workflow. Local-only projects need only the local sample.

Each command sources one ignored file. Keep `run/.env` as the default and use `RUN_ENV_FILE` to select an alternate copy, such as `run/.env.ghcr-deploy`. Ignore those private copies in Git and exclude them from the Docker build context. Keep the checked-in examples available for users to copy.

In the generated root README, name the supported choices in plain language and link each choice to the corresponding instructions. Put the simplest working command or the OCI Console quick start in the README itself. For published images, lead with the real image reference and show how to run it with local Docker or on OCI. For script-driven workflows, `run/README.md` must show the matching sample, exactly what to fill in, the copy command, and the exact validation and run commands with the same environment file. Show how to tell the operation worked.

## Determine the actual inputs

Inspect application entrypoints, configuration modules, adapters, framework/SDK setup, package commands, `run/` scripts, Dockerfiles, Compose files, CI, and deployment definitions. Treat searches as discovery, then trace consumers and defaults. Exclude dependencies, generated files, and test-only variables from the application inventory. Inspect tests for expected behavior, not as proof that a setting is used in production.

For Python, trace `os.environ`, imported `environ`, `os.getenv`, configuration wrappers, and settings models such as Pydantic Settings when used. For FastAPI + JavaScript, inspect browser build configuration separately; values delivered to browser code are public and must not receive server credentials.

For each project-owned input, establish its consumer and operation (`local`, image `build`, `deploy`, or deployed runtime), whether it is required or conditional, the condition, any real default, accepted format/range, and whether it is sensitive. A lookup with a fallback is not automatically optional: follow later validation and actual behavior. Distinguish unset from empty, and preserve the code's actual fallback semantics. Requirements that add a setting must also update its consumer and validator; resolve contradictions between requirements and code rather than inventing configuration.

Check indirect consumers before retiring a name: shared config loaders, aliases, generated code inputs, OCI SDK credential providers, framework-prefixed settings, Docker ARG/ENV, CI injection, documented external integrations, and operator overrides. Computed names or unresolved external consumers are uncertain, not defunct. Retain uncertain entries in both files and report what needs verification. A missing text-search match alone is never sufficient evidence of obsolescence.

Do not list ambient tools' variables such as PATH or HOME as application inputs. Document `RUN_ENV_FILE` as a launcher override, not a setting inside the file it selects. Do not add speculative OCI credential settings: include the variables actually consumed by the chosen provider or adapter, and verify provider behavior against its documentation when uncertain. Keep local SDK authentication, operator CLI authentication, private-image pull authentication, and deployed workload identity distinct.

## Regenerate the example, then mirror it locally

Choose the example for the operation and its selected ignored copy. With no override the local pair is `run/.env.example` and `run/.env`. When `RUN_ENV_FILE` selects a different private file, match it to the documented sample for that workflow. Refresh all affected checked-in examples and limit edits to the explicitly selected private file. Reconcile names and metadata without exposing local values in tool output, chat, logs, patches, tracked files, or test fixtures. Use local code to read/write sensitive files without printing their contents; report names and status only. Do not source a local file merely to inventory it: shell configuration can execute commands.

Regenerate each affected example from its current consumers, using the sample layout above. Do not merely append newly discovered names to an old example. Never use real local values as the source for example values: derive safe defaults from code and use commented placeholders where operator input is needed.

Make the active part of the selected real env mirror the regenerated example: the same supported variable names, section order, variable order, and concise explanations, with the user's existing values and intentional active optional overrides carried across. Mirroring is structural, not a value copy from the example. Review shell-expansion dependencies before choosing the example's order so moving an assignment does not change its meaning; if a user expression cannot be safely moved, preserve it and report the exception. Keep unresolved inputs in both files with a short review note rather than falsely classifying them as defunct.

- A setting absent from one workflow can still be active in another. Check all consumers before classifying a setting as defunct. If the selected private file intentionally serves multiple workflows, preserve its active settings for each.
- Include only supported inputs and intentional operator overrides. Prefer a commented override for a value the code already defaults correctly; do not fill local files with optional empty assignments that suppress real defaults. Do not duplicate derived inputs or future container settings.
- Preserve existing active values and unrelated comments. Add new required names with an unset/commented placeholder and a clear missing-value status; never invent a credential, resource identifier, or production setting to make validation pass. Add a new optional override commented out unless the application truly needs an assignment. Create a missing local file from the example only as part of an authorized local setup/sync; keep it ignored and restrict its permissions to the user.
- For a variable proven unused in all supported operations, remove its entry from every affected example. Move the original local assignment and its associated explanation out of the active sections into one `# Defunct values` section at the very end of the selected local file. Retain the assignment and value as comments under a short `# DEFUNCT: NAME — reason` marker. Preserve earlier archived entries, avoid duplicate archive sections or entries on repeat syncs, and omit the section when there is nothing to archive. Comment every physical line of multiline assignments so nothing remains active. Do not delete the saved value or add the defunct name to the example.
- If a local file is absent, do not create one solely to archive a removed example variable. If a defunct name becomes active again, restore its preserved value only after confirming it is the same setting and still valid for its new use. Treat renames explicitly; do not silently copy sensitive values to a different meaning or destination.
- Preserve quoting, exports, expansion expressions, line continuations, file permissions, and user-only access. Do not flatten shell expressions into guessed values. For syntax that cannot be safely reconciled, leave that portion unchanged and report the variable name and limitation. Use a temporary file with restrictive permissions and atomic replacement for edits; leave the original intact on failure. A second sync must make no further changes.

Confirm ignore rules cover the selected local file. If an explicitly selected file is tracked, do not stage its values or silently change repository history; explain the conflict and continue work on the safe example/validator changes.

## Regenerated application versions

Treat code regeneration as an environment-maintenance event when the generated
application's inputs change. Keep the manifest, generated/exported environment examples,
private active names/order/comments, and validators consistent with the new code.
If requirements are unchanged, carry existing values forward without credential re-entry.

When an application stores immutable generated versions, inherit configuration only
from the explicitly selected predecessor in that same effort. Create the new version's
private file with retained raw assignments, new required names unset, and retired
values commented in one final Defunct values section. Preserve the prior version's
private file for its own code; do not inherit its installed virtualenv or ready/verified
status. Never discover credentials by searching sibling projects, prompts, shell exports
or other saved apps. The generated example and export must contain no private values.
Keep file reconciliation outside model generation, and make repeated reconciliation
idempotent. Run/check operations validate without rewriting configuration.

## Validate before the selected operation

Generate or update a project-native configuration validator and give it a documented command in `run/README.md`. Centralize rules with the application's existing configuration loader where practical; avoid separate handwritten lists that drift. The validator is read-only: ordinary launch/build/deploy commands must not rewrite either environment file. Source review and sync happen when Codex changes the code/configuration or the user requests a sync.

Have local launch, image build/push, and deployment entrypoints invoke validation for their own operation before application startup, image build/push, or OCI mutations. Reuse the same resolved configuration as the consuming operation, including its documented environment/file precedence, defaults, auth mode, and `RUN_ENV_FILE` selection. Avoid executing a sourceable environment file twice. Do not require deployment settings for a local run, runtime credentials merely to compile an image, or registry login to run an already-built image. Image build/push may legitimately require build-specific credentials; validate only those it actually uses.

Reject missing required inputs, active placeholders, invalid types/ranges/enums, inconsistent auth modes, and invalid conditional combinations. Validate optional inputs when supplied, but permit absence when the consumer has a valid default. Resolve supported shell expressions using the normal loader at operation time; never mistake the literal text of an unresolved expression for a valid value. Identify variable names and expected constraints in errors, never current values or complete secret-bearing URLs. A genuinely defunct saved comment is informational, not an active runtime input. Unknown active inputs need review rather than automatic deletion.

Configuration validity is separate from external readiness. A syntactically valid OCI identifier does not prove IAM authorization or resource existence; document that distinction and perform existing operation-specific external checks only within the authorized workflow. Do not contact OCI during sync or offline validation unless explicitly required and authorized for that operation.

## Verify and report

Use synthetic values to test missing required inputs, absent optional inputs/defaults, invalid supplied values, conditional auth, and isolation between local, OCIR build/deploy, GHCR publishing, and public-image deployment requirements when those workflows are supported. For sync code you add to an application, test that active values survive unchanged, new inputs are added safely, the real file mirrors the example’s active names/order/explanations while retaining local values and optional override activation, a defunct value moves to the single final archive section and disappears from the example, multiline values stay inactive, reintroduced settings are handled deliberately, alternate files are honored, and a second sync is a no-op. Ensure failures do not print synthetic secret sentinels. Add an entrypoint test showing invalid configuration prevents the target build/push/deploy command from running.

Check shell syntax and run the project's tests and relevant configuration checks. Report only added/changed/defunct/uncertain names, which operation they affect, and validation results. State whether the local file was present and synchronized; never imply that an uninspected local environment or live OCI target was validated. The structural project checker alone does not establish configuration validity.
