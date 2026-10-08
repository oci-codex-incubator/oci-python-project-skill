# OCI Python Project Standard

A reusable Codex skill and starter templates for OCI Python repositories.

The standard intentionally supports four shapes:

- **CLI** — an operator or automation tool built with Typer.
- **Streamlit** — a Python-first internal data dashboard.
- **Flask** — a small server-rendered web application.
- **FastAPI + JavaScript** — a browser application with a defined API and client-code boundary.

All four formats use `src/` packaging, `uv` dependency management, environment-based OCI configuration, `pytest`, and a small set of durable context and documentation files. A repository declares its selected shape in `.oci-project.yml`; the included checker can then verify the shared completion contract.

## Use the skill

Clone [oci-codex-incubator/oci-python-project-skill](https://github.com/oci-codex-incubator/oci-python-project-skill) and install or link the [`skills/oci-python-project`](skills/oci-python-project/SKILL.md) directory as a Codex skill, then ask Codex to create an OCI Python project. The skill asks for only the choices that change the implementation: project purpose, UI shape, OCI services, authentication/deployment model, and delivery requirements. It explicitly asks whether to support local running only or OCI Container Instances as well, and establishes Load Balancer ownership when relevant. Generated projects always have a root `run/` directory with one sample environment file, a local runner, and a detailed operational README. The sample separates Required, Local, and Container settings and marks required inputs, optional inputs, and defaults. Container projects add `run/build-push-image.sh` and `run/deploy-container-instance.sh`; both use the same ignored `run/.env` as the local runner.

## Local and container operations

Generated projects use one ignored `run/.env`, copied from `run/.env.example`. The example has **Required**, **Local**, and **Container** sections. Each setting identifies whether it is required for a particular command, optional, or has a default. `run/local.sh` runs the project locally. `RUN_ENV_FILE=/path/to/file` selects another configuration file for any run script.

For an OCI Container Instance deployment, the skill adds a Dockerfile and two project-specific scripts:

1. `run/build-push-image.sh` builds the application image and pushes its explicit tag to OCIR.
2. `run/deploy-container-instance.sh` checks the OCI target and deploys that same image tag. Replacing a running image is an explicit operation, with the project's rollout and rollback documented in `run/README.md`.

The project chooses whether its deploy script manages Load Balancer backends or reports the new instance address for a separately managed Load Balancer. Required OCI resources, IAM permissions, health checks, and network access are documented for that choice. See the [container deployment guidance](skills/oci-python-project/references/container-deployment.md) for the configuration and script contract.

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
