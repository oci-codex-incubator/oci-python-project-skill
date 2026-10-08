# Running __PROJECT_NAME__

This directory is the project’s operational interface. Scripts resolve the repository root and validate configuration before starting; rerunning a local command does not change project state.

## Local development

```bash
uv sync --all-groups
cp run/.env.example run/.env
./run/local.sh
```

`run/.env` is the one sourceable configuration file for local and container commands and is ignored by Git. Its Required, Local, and Container sections identify required inputs, optional inputs, and defaults. Set `PROJECT_RUN_COMMAND` only when changing the launch behavior. Optional OCI SDK configuration is documented in the file; use a local OCI profile or the project’s documented alternative authentication method. Use another file without modifying Git-tracked configuration with `RUN_ENV_FILE=/secure/path/project.env ./run/local.sh`.

## Tests and checks

```bash
uv run pytest
uv run ruff check .
python scripts/check_project.py .
```

## Container deployment

This starter is local-only. For OCI Container Instances, add `run/build-push-image.sh` and `run/deploy-container-instance.sh`. Extend the Container section of the same `run/.env.example` with every required input, optional setting, and default. Document the image, existing network inputs, any Load Balancer ownership and inputs, health endpoint, rollout, and rollback here.
