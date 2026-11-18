# OCI Python Project Standard

A reusable Codex skill and starter templates for OCI Python repositories.

## Common prompts

Use these in the application repository after installing `oci-python-project`. Replace bracketed text with your project details. The [full prompt guide](https://github.com/oci-codex-incubator/.github/blob/main/docs/prompts.md) has expanded copyable versions.

| Task | Ask Codex |
| --- | --- |
| Plan an app | Apply `oci-python-project`. Plan an OCI Python app for [users] to [outcome] using [OCI services]. Create PROJECT_PLAN.md and stop before implementation. |
| Build the app | Apply `oci-python-project`. Build the approved PROJECT_PLAN.md, verify it, and explain the first useful local operation. |
| Update an existing app | Apply `oci-python-project` to this OCI app while preserving its public behavior. Verify and document necessary exceptions. |
| Update configuration | Apply `oci-python-project`. **Update my environment files based on code changes.** Preserve local values, mirror the regenerated example, and archive defunct values as inactive comments at the end. |
| Prepare containers | Apply `oci-python-project`. **Set me up for Container deployment to OCI.** Prepare and verify the OCI Container Instances/OCIR scripts, configuration, and run guide; do not build/push images or deploy yet. |
| Create a reference app | Use the [reference-app planning and build/test/commit prompts](https://github.com/oci-codex-incubator/.github/blob/main/docs/reference-app-prompts.md) in a separate empty application repository. |
| Contribute | Follow the separate **[contribution guide](https://github.com/oci-codex-incubator/.github/blob/main/CONTRIBUTING.md)** for a PR or new-project handoff. |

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

## Maintaining this skill

Run `python3 scripts/verify_templates.py` to materialize every starter in a temporary directory, replace placeholders (including package paths), generate a lockfile, install from that lockfile, and run checks, tests, builds, cleanup where applicable, and the structural checker. Select one format with `--format NAME` (cli, streamlit, flask, fastapi-js). Requires Python 3.12+, uv, and access to the requested Python version and package-registry access; it needs no OCI credentials and changes no cloud resources. CI runs each format independently. Generated test projects are removed afterward.

Run `python3 -m unittest discover -s tests -v` for checker regressions. Use `--python 3.12` or `--python 3.13` with the template verifier to select its interpreter.

See the [organization contribution guide](https://github.com/oci-codex-incubator/.github/blob/main/CONTRIBUTING.md), [licensing guidance](https://github.com/oci-codex-incubator/.github/blob/main/docs/licensing.md), and [project catalog and roadmap](https://github.com/oci-codex-incubator/.github/blob/main/docs/projects.md). To generate an independent example later, use the [reference-application prompts](https://github.com/oci-codex-incubator/.github/blob/main/docs/reference-app-prompts.md).

## Keep environment settings in sync

Ask Codex to apply `oci-python-project` after code or requirements change configuration:

> Update the environment based on code. Scan the application, config loaders, run scripts, and container definitions for actual required, optional, conditional, and defaulted inputs. Regenerate run/.env.example with concise explanations, then make the selected ignored local env mirror its active names, ordering, and explanations while preserving my values and intentional optional overrides. Move proven-unused local assignments to one final Defunct values section as inactive comments marked DEFUNCT; omit them from the example. Keep uncertain indirect consumers for review. Update and test read-only validation for local running, image build/push, and deployment before those operations; report names and results without displaying values.

This is a source-review workflow performed by Codex, not a claim that the structural checker can infer every environment requirement. See the [environment workflow](skills/oci-python-project/references/environment-configuration.md). Existing applications receive project-specific validators or reuse their existing configuration loader; normal run/build/deploy commands validate without rewriting env files.
