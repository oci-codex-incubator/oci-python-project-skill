# Project contract

Every project adopting this standard has the following shape. The goal is a predictable reading order: purpose and operations first, package code second, tests alongside it, and durable decisions in `docs/`.

```text
.
├── .gitignore
├── .oci-project.yml
├── AGENTS.md
├── README.md
├── pyproject.toml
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
deployment: local # local | container | function | oci-devops
exceptions: []
```

- `README.md` states the purpose, prerequisites, setup, test/lint commands, and one useful first operation.
- `docs/architecture.md` identifies boundaries, OCI service interactions, data sensitivity, and error/observability strategy.
- `docs/requirements.md` lists OCI resources, IAM permissions in least-privilege language, required environment variables, and deployment prerequisites. Never put secret values in it.
- `AGENTS.md` provides only project-local working context: package map, safe development commands, verification commands, and constraints.
- Keep local `.env`, OCI config directories, private keys, coverage, caches, and build artifacts ignored.

## Completion rule

A repository is structurally complete only when the contract paths exist, its manifest matches its implementation format, the relevant entry point exists, tests/lint pass, and `check_project.py` passes. This is a baseline—not evidence that IAM policies, live OCI integrations, or production deployment are correct. Starter assets intentionally omit `uv.lock`, because it must be generated after placeholder replacement with `uv lock`.
