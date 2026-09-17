---
name: oci-python-project
description: Create or standardize a Python project that uses Oracle Cloud Infrastructure, choosing the organization’s CLI, Streamlit, Flask, or FastAPI plus JavaScript format.
metadata:
  short-description: Create standardized OCI Python projects
---

# OCI Python Project

Create a readable, reviewable OCI Python repository. Use this skill when starting an OCI-backed Python project or bringing one into the organization standard. Do not use it for a standalone script or a project that does not call OCI services.

## Start with the smallest decision set

Establish the project purpose, primary users, OCI services it calls, how it will authenticate, and its deployment target. If any of those are already evident from the request or repository, retain them rather than asking again.

Always resolve the run/deployment choice before generating files. Ask: **“Should this project support local running only, or OCI Container Instances behind an OCI Load Balancer as well?”** Do not assume a container deployment from the presence of a browser UI. For the container choice, also establish the compartment, region, image registry/repository, subnet/network, Load Balancer, listener, backend set, health check, public/private exposure, and the authentication used by the deployed workload. A local-only project must not receive unused OCI deployment scripts or a speculative Dockerfile.

Choose one project format before generating code. Present the choices and a brief recommendation based on the user’s workflow:

- **CLI** for an operator-run command, scheduled job, or CI automation. Use the CLI template and the `typer` command boundary.
- **Streamlit** for an internal, data-centric dashboard where Python-first iteration matters more than a custom browser architecture.
- **Flask** for a small server-rendered web application or an existing Flask ecosystem integration.
- **FastAPI + JavaScript** for a durable interactive web application with a separately organized HTTP API and browser code. Prefer it when the UI needs rich client behavior, independent API consumers, or a longer-lived frontend.

If none is suitable, propose a format only when there is a concrete reason it is a better fit; record that exception in the manifest and architecture document. Do not introduce a frontend framework merely because a browser UI exists.

Read [the project contract](references/project-contract.md) for every project. Then read the relevant format guide: [CLI](references/cli-format.md), [Streamlit](references/streamlit-format.md), [Flask](references/flask-format.md), or [FastAPI + JavaScript](references/fastapi-js-format.md).

## Build the repository

Use the matching asset template as the starting shape. Replace every `__PROJECT_SLUG__` and `__PROJECT_NAME__` placeholder. Keep the mandatory paths and the dependency grouping defined in the contract; add domain modules beneath `src/<package>/` rather than creating top-level implementation directories.

Every project has a root `run/` directory. Copy its checked-in `run/.env.example`, `run/README.md`, and `run/local.sh`; never commit the copied `run/.env`. Keep the top-level README terse: prerequisites, the three-to-five-command local quick start, and a link to `run/README.md` for every run/build/deployment option. `run/.env.example` is a sourceable shell file with commented **Required**, **Optional local**, **Optional container**, and **Generic** sections. It contains names and safe examples only—never credentials or OCIDs.

Make every `run/*.sh` script idempotent. It must use strict shell mode, resolve the repository root rather than relying on the current directory, load a named configuration file, validate all required variables and prerequisites before it changes OCI state, and print actionable configuration errors. Make “create” operations converge by looking up an existing named resource first; document the deliberate immutable/replacement behavior for container images and revisions. Do not silently create network, IAM, vault, or Load Balancer resources outside the explicitly documented deployment configuration.

For the Container Instances + Load Balancer choice, add a production-appropriate `Dockerfile`, `.dockerignore`, `run/container.env.example`, `run/build-container.sh`, and `run/deploy-oci-container-lb.sh`. The deployment README must enumerate all inputs, prerequisites, build/push/run/deploy commands, health endpoint, ownership boundaries, and rollback. The deploy script validates OCI CLI authentication and every required resource ID/name before changes, makes image/repository and Container Instance creation/update behavior explicit, and converges the Load Balancer backend and listener only within the named existing Load Balancer. Record `deployment: container` and the Load Balancer requirements in `.oci-project.yml`, `docs/requirements.md`, and `docs/architecture.md`.

Model OCI client creation behind a small adapter or service boundary. Load configuration from environment variables or workload identity at runtime; do not place tenancy OCIDs, private keys, user OCIDs, fingerprints, endpoints, or secrets in source, tests, fixtures, documentation, or the manifest. Add least-privilege IAM requirements to `docs/requirements.md` in human-readable form.

Record the selected format, Python version, OCI services, and required documentation in `.oci-project.yml`. Keep `AGENTS.md` concise and project-specific: architecture, safe commands, test commands, and constraints—not a duplicate of the README.

## Complete and verify

Before declaring the project complete:

1. Run the dependency manager’s test and lint commands.
2. Run `python scripts/check_project.py .` (or the organization-provided copy) from the project root.
3. Confirm `README.md` has a terse local quick start and links to `run/README.md`; confirm that `run/README.md` explains every supported run/build/deployment option while `docs/` explains durable decisions and operational requirements.
4. Check that no credentials, OCI configuration files, or generated artifacts will be committed.

If standardizing an existing repository, preserve its working public interfaces unless the user explicitly requests a breaking change. Explain any exception to the contract in the manifest’s `exceptions` list and in `docs/architecture.md`.
