# Project context

- Route boundary: `src/__PROJECT_SLUG__/app.py`; templates and static files stay in the package.
- Commands: `uv run flask --app __PROJECT_SLUG__.app run`, `uv run pytest`, `uv run ruff check .`.
- Never commit OCI credentials, configuration files, or private keys.
