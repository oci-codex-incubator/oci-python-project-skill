# Project context

- Package: `src/__PROJECT_SLUG__/`; route boundary: `app.py`; browser code: `static/`.
- Commands: `uv run pytest`, `uv run ruff check .`, `uv run uvicorn __PROJECT_SLUG__.app:app --reload`.
- Add OCI calls behind modules in `src/__PROJECT_SLUG__/services/`.
- Never commit OCI credentials, configuration files, or private keys.
