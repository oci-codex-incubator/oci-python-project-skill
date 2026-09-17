# Running __PROJECT_NAME__

This directory is the project’s operational interface. Scripts resolve the repository root and validate configuration before starting; rerunning a local command does not change project state.

## Local development

```bash
uv sync --all-groups
cp run/.env.example run/.env
./run/local.sh
```

`run/.env` is sourceable shell configuration and is ignored by Git. Set `PROJECT_RUN_COMMAND` only when changing the launch behavior. Optional OCI SDK configuration is documented in the file; use a local OCI profile or the project’s documented alternative authentication method. Use another file without modifying Git-tracked configuration with `RUN_ENV_FILE=/secure/path/project.env ./run/local.sh`.

## Tests and checks

```bash
uv run pytest
uv run ruff check .
python scripts/check_project.py .
```

## Container deployment

This starter is local-only. If Container Instances behind an OCI Load Balancer are required, generate the container artifacts described in the project standard and document the image, existing network/Load Balancer inputs, health endpoint, rollout, and rollback here.
