# __PROJECT_NAME__

Describe the operator problem this CLI solves.

## Quick start

```bash
uv sync --all-groups
cp run/.env.example run/.env
./run/local.sh
uv run __PROJECT_SLUG__ --help
uv run pytest
uv run ruff check .
```

Copy `run/.env.example` to `run/.env` and adjust it before starting. See [run/README.md](run/README.md) for all run, build, and deployment options.
