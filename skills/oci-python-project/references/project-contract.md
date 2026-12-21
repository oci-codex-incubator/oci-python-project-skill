# Project contract

Every project adopting this standard has the following shape. The goal is a predictable reading order: purpose and operations first, package code second, tests alongside it, and durable decisions in `docs/`.

```text
.
├── .gitignore
├── .oci-project.yml
├── AGENTS.md
├── README.md
├── pyproject.toml
├── run/
│   ├── .env.example
│   ├── README.md
│   └── local.sh
├── docs/
│   ├── architecture.md
│   ├── requirements.md
│   └── decisions/
├── src/
│   └── <package>/
├── tests/
└── uv.lock
```

## Required conventions

- Use Python 3.12 or later unless an OCI client or platform constraint requires a documented exception.
- Use `uv` and a committed `uv.lock`. Put runtime dependencies in `project.dependencies` and test/lint tooling in a named development dependency group.
- Use a `src` layout. Package names are lowercase snake case; repository slugs may use hyphens.
- Place OCI SDK client construction and OCI-specific operations in explicit adapters/services, not import-time module globals or request/command handlers.
- `.oci-project.yml` is required and uses this schema:

```yaml
standard_version: 1
format: cli # cli | streamlit | flask | fastapi-js
python: ">=3.12"
oci_services:
  - object-storage
deployment: local # local | container
exceptions: []
```

- `README.md` states the purpose, prerequisites, setup, test/lint commands, and one useful first operation.
- `README.md` is intentionally terse and links to `run/README.md` for the complete operational guide.
- `run/` contains the sourceable local `.env.example`, `local.sh`, workflow-specific samples for supported container options, and the operations guide. Scripts load one ignored file using the `run/.env` default or `RUN_ENV_FILE`. Follow the [environment guide](environment-configuration.md#sample-files-and-run-choices) for sample layout and README choices.
- A project with `deployment: container` also has `Dockerfile`, `.dockerignore`, `run/build-push-image.sh` and `run/deploy-container-instance.sh`. It uses named, pre-existing OCI networking resources; Load Balancer ownership is explicit, including when backend setup is a separate operator step. If GHCR publishing is selected, provide `run/publish-ghcr.sh` (or preserve an existing GHCR publishing entrypoint). For a published image, the root README gives local Docker and OCI quick starts that use the existing image.
- `docs/architecture.md` identifies boundaries, OCI service interactions, data sensitivity, and error/observability strategy.
- `docs/requirements.md` lists OCI resources, IAM permissions in least-privilege language, required environment variables, and deployment prerequisites. Never put secret values in it.
- `AGENTS.md` provides only project-local working context: package map, safe development commands, verification commands, and constraints.
- Keep local `.env`, OCI config directories, private keys, coverage, caches, and build artifacts ignored.

## Completion rule

A repository is structurally complete only when the contract paths exist, its manifest matches its implementation format, the relevant entry point exists, tests/lint pass, and `check_project.py` passes. This is a baseline—not evidence that IAM policies, live OCI integrations, or production deployment are correct. Starter assets intentionally omit `uv.lock`, because it must be generated after placeholder replacement with `uv lock`.

## Deployment support

`local` and `container` are the maintained workflows. The checker also recognizes legacy `function` and `oci-devops` values for compatibility; these have no starter or verified deployment workflow here. Existing users must document their own implementation and verification. Do not select them for a new generated project without an explicit extension to this standard.

## Environment lifecycle

Follow [the environment workflow](environment-configuration.md) whenever code or requirements change configuration. Regenerate each affected example from its current consumers. Mirror the matching sample in the selected private file while retaining user values and active settings for any other workflows that file serves. Preserve local values; remove proven-defunct names from the example and retain their values as commented, clearly marked DEFUNCT entries in one final Defunct values section only in the selected ignored local file. Unknown indirect consumers remain unresolved rather than being retired by a search alone. Local run, image build/push, and deploy commands use read-only, operation-specific validation before their work; the structural checker cannot validate these semantics.
