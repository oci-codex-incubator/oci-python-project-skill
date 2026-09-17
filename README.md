# OCI Python Project Standard

A reusable Codex skill and starter templates for OCI Python repositories.

The standard intentionally supports four shapes:

- **CLI** — an operator or automation tool built with Typer.
- **Streamlit** — a Python-first internal data dashboard.
- **Flask** — a small server-rendered web application.
- **FastAPI + JavaScript** — a browser application with a defined API and client-code boundary.

Both shapes use `src/` packaging, `uv` dependency management, environment-based OCI configuration, `pytest`, and a small set of durable context and documentation files. A repository declares its selected shape in `.oci-project.yml`; the included checker can then verify the shared completion contract.

## Use the skill

Install or link the [`skills/oci-python-project`](skills/oci-python-project/SKILL.md) directory as a Codex skill, then ask Codex to create an OCI Python project. The skill asks for only the choices that change the implementation: project purpose, UI shape, OCI services, authentication/deployment model, and delivery requirements. It explicitly asks whether to support local running only or OCI Container Instances behind an OCI Load Balancer. Generated projects always have a root `run/` directory with a sample environment file, local runner, and detailed operational README; container artifacts are added only for the container option.

## Verify a repository

From a project that follows this standard:

```bash
python path/to/check_project.py .
```

The checker validates required files, the manifest, package layout, and the format-specific entry point. It does not replace tests, security review, or OCI deployment validation.

## Repository contents

- `skills/oci-python-project/` — the Codex skill, its decision guide, and starter assets.
- `scripts/check_project.py` — a dependency-free completion-contract checker.
- `skills/oci-python-project/assets/ci/check-project-standard.yml` — a CI workflow adopters can copy to run the checker in their repository.

The templates contain `__PROJECT_SLUG__` and `__PROJECT_NAME__` placeholders. Replace them when creating a project; do not use them as literal names.
