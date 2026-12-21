---
name: oci-python-project
description: Create or standardize OCI Python projects (CLI, Streamlit, Flask, or FastAPI plus JavaScript), and synchronize their environment configuration with application code and operational requirements.
metadata:
  short-description: Create standardized OCI Python projects
---

# OCI Python Project

Create a readable, reviewable OCI Python repository. Use this skill when starting an OCI-backed Python project or bringing one into the organization standard. Do not use it for a standalone script or a project that does not call OCI services.

## Environment maintenance

For a request to sync or audit an existing application's environment configuration, read [the environment workflow](references/environment-configuration.md), inspect code and operational requirements, and regenerate the example from current code, mirror its supported names/order/explanations in the selected ignored local file while preserving values, and update operation-specific validators. Preserve active values; remove proven-defunct inputs from the example while retaining their values as inactive comments in one final Defunct values section of the local file. Keep uncertain inputs until indirect consumers are resolved. Do not print local values. Retain established format and deployment choices; a configuration-only request does not need a new project questionnaire.

For regenerated applications, this applies on every generation that changes environment
requirements: update the affected generated examples and reconcile the explicitly selected
private environment as part of the same change. Carry existing assignments forward in the
example's order, leave new required names unset, and comment retired assignments under
one final Defunct values section. Unchanged requirements must not require credential
re-entry. See the regeneration details in the environment workflow.

## GHCR publishing and published-image quick starts

For a request to enable GHCR publishing or document how to run a published container, read [the GHCR publishing and consumption guide](references/ghcr-publishing.md). Retain the application's existing container and OCI choices. Generate the PAT-backed publisher when GHCR is requested. Put a short, separate root README quick start for running the published image locally with Docker or directly on OCI without a build. A maintainer's publication and a reader's run command are independent.

## Start with the smallest decision set

Establish the project purpose, primary users, OCI services it calls, how it will authenticate, and its deployment target. If any of those are already evident from the request or repository, retain them rather than asking again.

Always resolve the run/deployment choice before generating files. Ask: **“Should this project support local running only, or OCI Container Instances as well?”** Do not assume a container deployment from the presence of a browser UI. For the container choice, establish the compartment, region, image registry/repository, subnet/network, workload authentication, port and health endpoint, and public/private exposure. If a Load Balancer is part of the design, establish whether the scripts manage its backend or it is managed separately; collect listener, backend set, and health check details only for the script-owned portion. A local-only project must not receive unused OCI deployment scripts or a speculative Dockerfile.

Choose one project format before generating code. Present the choices and a brief recommendation based on the user’s workflow:

- **CLI** for an operator-run command, scheduled job, or CI automation. Use the CLI template and the `typer` command boundary.
- **Streamlit** for an internal, data-centric dashboard where Python-first iteration matters more than a custom browser architecture.
- **Flask** for a small server-rendered web application or an existing Flask ecosystem integration.
- **FastAPI + JavaScript** for a durable interactive web application with a separately organized HTTP API and browser code. Prefer it when the UI needs rich client behavior, independent API consumers, or a longer-lived frontend.

If none is suitable, propose a format only when there is a concrete reason it is a better fit; record that exception in the manifest and architecture document. Do not introduce a frontend framework merely because a browser UI exists.

Read [the project contract](references/project-contract.md) for every project. Then read the relevant format guide: [CLI](references/cli-format.md), [Streamlit](references/streamlit-format.md), [Flask](references/flask-format.md), or [FastAPI + JavaScript](references/fastapi-js-format.md).

## Build the repository

Use the matching asset template as the starting shape. Replace every `__PROJECT_SLUG__` and `__PROJECT_NAME__` placeholder. Keep the mandatory paths and the dependency grouping defined in the contract; add domain modules beneath `src/<package>/` rather than creating top-level implementation directories. Copy the [bundled project checker](scripts/check_project.py) to `scripts/check_project.py` in the target project.

Every project has a root `run/` directory with a local `run/.env.example`, `run/README.md`, and `run/local.sh`. Give each selected container workflow its own focused sample using [the environment configuration guide](references/environment-configuration.md). Use one short comment per section and put detailed setup in `run/README.md`. The root README names the supported ways to run the project and links to the matching setup. Keep all private environment copies ignored.

Make `run/*.sh` scripts safe to rerun and explicit about any repeatable side effect, such as repushing an image tag. It must use strict shell mode, resolve the repository root rather than relying on the current directory, load a named configuration file, validate all required variables and prerequisites before it changes OCI state, and print actionable configuration errors. Make “create” operations converge by looking up an existing named resource first; document whether an image tag can be repushed and how a new image replaces the running instance. Do not silently create network, IAM, vault, or Load Balancer resources outside the explicitly documented deployment configuration.

For the Container Instances choice, read [the container deployment guide](references/container-deployment.md). Add a production-appropriate `Dockerfile`, `.dockerignore`, `run/build-push-image.sh`, and `run/deploy-container-instance.sh`. Each script loads one ignored file, defaulting to `run/.env` with `RUN_ENV_FILE` as an override. Put image, registry, network, runtime, and script-owned Load Balancer inputs in the sample for the workflow that uses them. Separate required values from optional values and documented defaults; do not require build-only values to run the deploy script or deploy-only values to build an image. The deployment README must enumerate prerequisites, configuration, build/push/deploy commands, health endpoint, ownership boundaries, and rollback. The build script validates registry authentication and makes repository/image-tag behavior explicit. The deploy script validates OCI CLI authentication and every required resource ID/name before changes, makes Container Instance creation and image replacement behavior explicit, and changes Load Balancer resources only when the project explicitly assigns them to the script. Record `deployment: container` in `.oci-project.yml` and the chosen network/Load Balancer ownership in `docs/requirements.md` and `docs/architecture.md`.

Model OCI client creation behind a small adapter or service boundary. Load configuration from environment variables or workload identity at runtime; do not place tenancy OCIDs, private keys, user OCIDs, fingerprints, endpoints, or secrets in source, tests, fixtures, documentation, or the manifest. Add least-privilege IAM requirements to `docs/requirements.md` in human-readable form.

Record the selected format, Python version, OCI services, and required documentation in `.oci-project.yml`. Keep `AGENTS.md` concise and project-specific: architecture, safe commands, test commands, and constraints—not a duplicate of the README.

Read [the environment workflow](references/environment-configuration.md) when creating configuration or changing code that adds, removes, or changes an input. Keep the affected samples, the selected private file when available, and validation synchronized with actual consumers. Integrate read-only validation into local, image build/push, and deployment entrypoints for the operation they perform; a structural check does not establish valid configuration.

## Complete and verify

Before declaring the project complete:

1. Run the dependency manager’s test and lint commands.
2. Run `python scripts/check_project.py .` from the project root.
3. Confirm `README.md` names the run choices and links to their setup in `run/README.md`; confirm that `run/README.md` explains every supported run/build/deployment option while `docs/` explains durable decisions and operational requirements.
4. Verify environment sync, operation-specific validation, and preservation of local values under the [environment workflow](references/environment-configuration.md); report any unavailable local configuration separately.
5. Check that no credentials, OCI configuration files, or generated artifacts will be committed.

If standardizing an existing repository, preserve its working public interfaces unless the user explicitly requests a breaking change. Explain any exception to the contract in the manifest’s `exceptions` list and in `docs/architecture.md`.
