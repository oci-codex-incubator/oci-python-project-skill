# OCI Python Project Standard

A reusable Codex skill and starter templates for OCI Python repositories.

In Codex, type `$oci-python-project` to select the installed skill. In ChatGPT, type `@` and select **OCI Python Project**.

## Common prompts

Use these in the application repository after installing `oci-python-project`. Replace bracketed text with your project details. The [full prompt guide](https://github.com/oci-codex-incubator/.github/blob/main/docs/prompts.md) has expanded copyable versions.

| Task | Ask Codex |
| --- | --- |
| Plan an app | Use `$oci-python-project`. Plan an OCI Python app for [users] to [outcome] using [OCI services]. Create PROJECT_PLAN.md and stop before implementation. |
| Build the app | Use `$oci-python-project`. Build the approved PROJECT_PLAN.md, verify it, and explain the first useful local operation. |
| Update an existing app | Use `$oci-python-project` to standardize this OCI app while preserving its public behavior. Verify and document necessary exceptions. |
| Update configuration | Use `$oci-python-project`. **Update my environment files based on code changes.** Preserve local values, mirror the regenerated example, and archive defunct values as inactive comments at the end. |
| Prepare containers | Use `$oci-python-project`. **Set me up for Container deployment to OCI.** Prepare and verify the OCI Container Instances/OCIR scripts, configuration, and run guide; do not build/push images or deploy yet. |
| Publish to GHCR | Use `$oci-python-project` to add PAT-backed GHCR publishing and document how to run the published image locally or on OCI without building. |
| Create a reference app | Use the [reference-app planning and build/test/commit prompts](https://github.com/oci-codex-incubator/.github/blob/main/docs/reference-app-prompts.md) in a separate empty application repository. |
| Contribute | Follow the separate **[contribution guide](https://github.com/oci-codex-incubator/.github/blob/main/CONTRIBUTING.md)** for a PR or new-project handoff. |

The standard intentionally supports four shapes:

- **CLI** — an operator or automation tool built with Typer.
- **Streamlit** — a Python-first internal data dashboard.
- **Flask** — a small server-rendered web application.
- **FastAPI + JavaScript** — a browser application with a defined API and client-code boundary.

All four formats use `src/` packaging, `uv` dependency management, environment-based OCI configuration, `pytest`, and a small set of durable context and documentation files. A repository declares its selected shape in `.oci-project.yml`; the included checker can then verify the shared completion contract.

## Use the skill

Clone [oci-codex-incubator/oci-python-project-skill](https://github.com/oci-codex-incubator/oci-python-project-skill) and install or link the [`skills/oci-python-project`](skills/oci-python-project/SKILL.md) directory as a Codex skill, then ask Codex to create an OCI Python project. The skill asks for only the choices that change the implementation: project purpose, UI shape, OCI services, authentication/deployment model, and delivery requirements. It explicitly asks whether to support local running only or OCI Container Instances as well, and establishes Load Balancer ownership when relevant. Generated projects have a local sample, a local runner, and an operations guide under `run/`. Container projects add focused samples and scripts for the selected workflows.

## Local and container operations

For local development, copy `run/.env.example` into ignored `run/.env` and use `run/local.sh`. For container workflows, the application run guide tells you which focused sample to copy and how to select it with `RUN_ENV_FILE`.

For an OCI Container Instance deployment, the skill adds a Dockerfile and two project-specific scripts:

1. `run/build-push-image.sh` builds the application image and pushes its explicit tag to OCIR.
2. `run/deploy-container-instance.sh` checks the OCI target and deploys that same image tag. Replacing a running image is an explicit operation, with the project's rollout and rollback documented in `run/README.md`.

The project chooses whether its deploy script manages Load Balancer backends or reports the new instance address for a separately managed Load Balancer. Required OCI resources, IAM permissions, health checks, and network access are documented for that choice. See the [container deployment guidance](skills/oci-python-project/references/container-deployment.md) for the configuration and script contract.

## Publish to GHCR and run a release

With container support enabled, use `$oci-python-project` to add or update a GitHub Container Registry publisher. The generated `run/publish-ghcr.sh` uses a GitHub classic PAT with `write:packages` supplied by the invoking shell, then prints the pushed version tag and digest. The application's `run/README.md` explains the maintainer workflow.

After the package is public, the application's root README lists the verified image, a local Docker command, and OCI Container Instances Console steps. Both reader paths use the existing image and need no build or GitHub credentials. For projects with scripted OCI deployment, `OCI_IMAGE_REF` selects the public image using the existing deploy entrypoint.

For script-driven workflows, the application run guide shows which sample to copy and the exact commands to validate and run it with `RUN_ENV_FILE`. See the [sample layout](skills/oci-python-project/references/environment-configuration.md#sample-files-and-run-choices).

See the [GHCR publishing and consumption guide](skills/oci-python-project/references/ghcr-publishing.md) for the generated scripts, environment settings, and verification.

## Verify a repository

From the project root, after copying the bundled checker into `scripts/check_project.py`:

```bash
python scripts/check_project.py .
```

The checker validates required files, the manifest, package layout, and the format-specific entry point. It does not replace tests, security review, or OCI deployment validation.

## Repository contents

- `skills/oci-python-project/` — the Codex skill, its decision guide, and starter assets.
- `skills/oci-python-project/scripts/check_project.py` — the bundled, dependency-free completion-contract checker.
- `skills/oci-python-project/assets/ci/check-project-standard.yml` — a CI workflow adopters can copy to run the checker in their repository.

The templates contain `__PROJECT_SLUG__` and `__PROJECT_NAME__` placeholders. Replace them when creating a project; do not use them as literal names.

## Maintaining this skill

Run `python3 scripts/verify_templates.py` to materialize every starter in a temporary directory, replace placeholders (including package paths), generate a lockfile, install from that lockfile, and run checks, tests, builds, cleanup where applicable, and the structural checker. Select one format with `--format NAME` (cli, streamlit, flask, fastapi-js). Requires Python 3.12+, uv, and access to the requested Python version and package-registry access; it needs no OCI credentials and changes no cloud resources. CI runs each format independently. Generated test projects are removed afterward.

Run `python3 -m unittest discover -s tests -v` for checker regressions. Use `--python 3.12` or `--python 3.13` with the template verifier to select its interpreter.

See the [organization contribution guide](https://github.com/oci-codex-incubator/.github/blob/main/CONTRIBUTING.md), [licensing guidance](https://github.com/oci-codex-incubator/.github/blob/main/docs/licensing.md), and [project catalog and roadmap](https://github.com/oci-codex-incubator/.github/blob/main/docs/projects.md). To generate an independent example later, use the [reference-application prompts](https://github.com/oci-codex-incubator/.github/blob/main/docs/reference-app-prompts.md).

## Keep environment settings in sync

Ask Codex to use `$oci-python-project` after code or requirements change configuration:

> Update the environment based on code. Scan the application, config loaders, run scripts, and container definitions for actual required, optional, conditional, and defaulted inputs. Regenerate the affected workflow samples using short section comments. Sync only the selected ignored env to its matching sample, preserving my values and intentional overrides. Move proven-unused local assignments to one final Defunct values section as inactive comments marked DEFUNCT; omit them from the example. Keep uncertain indirect consumers for review. Update and test read-only validation for local running, image build/push, and deployment before those operations; report names and results without displaying values.

This is a source-review workflow performed by Codex, not a claim that the structural checker can infer every environment requirement. See the [environment workflow](skills/oci-python-project/references/environment-configuration.md). Existing applications receive project-specific validators or reuse their existing configuration loader; normal run/build/deploy commands validate without rewriting env files.
