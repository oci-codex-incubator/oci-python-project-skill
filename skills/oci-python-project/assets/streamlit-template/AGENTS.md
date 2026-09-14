# Project context

- UI boundary: `src/__PROJECT_SLUG__/app.py`; OCI calls belong in `services/`.
- Commands: `uv run streamlit run src/__PROJECT_SLUG__/app.py`, `uv run pytest`, `uv run ruff check .`.
- Never commit OCI credentials, configuration files, or private keys.
