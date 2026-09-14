---
name: oci-python-project
description: Create or standardize a Python project that uses Oracle Cloud Infrastructure, choosing the organization’s CLI or browser-dashboard format.
metadata:
  short-description: Create standardized OCI Python projects
---

# OCI Python Project

Create a readable, reviewable OCI Python repository. Use this skill when starting an OCI-backed Python project or bringing one into the organization standard. Do not use it for a standalone script or a project that does not call OCI services.

## Start with the smallest decision set

Establish the project purpose, primary users, OCI services it calls, how it will authenticate, and its deployment target. If any of those are already evident from the request or repository, retain them rather than asking again.

Choose one project format:

- **CLI** for an operator-run command, scheduled job, or CI automation. Use the CLI template and the `typer` command boundary.
- **Dashboard** for a browser-facing workflow. Use the dashboard template and FastAPI application boundary. Keep browser concerns in `templates/` and HTTP handlers; OCI calls remain in the package service layer.

Read [the project contract](references/project-contract.md) for every project. Then read the relevant format guide: [CLI](references/cli-format.md) or [Dashboard](references/dashboard-format.md).

## Build the repository

Use the matching asset template as the starting shape. Replace every `__PROJECT_SLUG__` and `__PROJECT_NAME__` placeholder. Keep the mandatory paths and the dependency grouping defined in the contract; add domain modules beneath `src/<package>/` rather than creating top-level implementation directories.

Model OCI client creation behind a small adapter or service boundary. Load configuration from environment variables or workload identity at runtime; do not place tenancy OCIDs, private keys, user OCIDs, fingerprints, endpoints, or secrets in source, tests, fixtures, documentation, or the manifest. Add least-privilege IAM requirements to `docs/requirements.md` in human-readable form.

Record the selected format, Python version, OCI services, and required documentation in `.oci-project.yml`. Keep `AGENTS.md` concise and project-specific: architecture, safe commands, test commands, and constraints—not a duplicate of the README.

## Complete and verify

Before declaring the project complete:

1. Run the dependency manager’s test and lint commands.
2. Run `python scripts/check_project.py .` (or the organization-provided copy) from the project root.
3. Confirm `README.md` explains local setup and a useful first action, while `docs/` explains the durable decisions and operational requirements.
4. Check that no credentials, OCI configuration files, or generated artifacts will be committed.

If standardizing an existing repository, preserve its working public interfaces unless the user explicitly requests a breaking change. Explain any exception to the contract in the manifest’s `exceptions` list and in `docs/architecture.md`.
