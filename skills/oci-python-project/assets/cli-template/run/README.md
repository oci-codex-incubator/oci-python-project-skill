# Running __PROJECT_NAME__

This directory is the project’s operational interface. Scripts resolve the repository root and validate configuration before starting; rerunning a local command does not change project state.

## Local development

```bash
uv sync --all-groups
cp run/.env.example run/.env
./run/local.sh
```

`run/.env` is the one sourceable configuration file for local and container commands and is ignored by Git. Its Required, Local, and Container sections identify required inputs, optional inputs, and defaults. Set `PROJECT_RUN_COMMAND` only when changing the launch behavior. Include OCI SDK overrides only when the implemented authentication provider consumes them; use the project’s documented authentication method. Use another file without modifying Git-tracked configuration with `RUN_ENV_FILE=/secure/path/project.env ./run/local.sh`.

## Tests and checks

```bash
uv run pytest
uv run ruff check .
python scripts/check_project.py .
```

## Container deployment

This starter is local-only. For OCI Container Instances, add `run/build-push-image.sh` and `run/deploy-container-instance.sh`. Extend the Container section of the same `run/.env.example` with every required input, optional setting, and default. Document the image, existing network inputs, any Load Balancer ownership and inputs, health endpoint, rollout, and rollback here.

## When configuration changes

Ask Codex to apply the project skill's environment-sync workflow after code or requirements add, change, or remove inputs. Regenerate the example from actual inputs and mirror its active structure and explanations in the local file while preserving values. Move proven-defunct local assignments to one final Defunct values section as inactive comments marked DEFUNCT, and omit them from the example. Document the application's read-only configuration-check command here as its settings are implemented, and invoke it before the applicable local/build/deploy operation. Report unresolved indirect consumers rather than deleting them. These starter scripts validate their launch command; generated applications must expand validation for their actual inputs and conditions.
