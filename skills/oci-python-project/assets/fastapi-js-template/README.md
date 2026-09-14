# __PROJECT_NAME__

Describe the user workflow and API boundary this application supports.

## Development

```bash
uv sync --all-groups
uv run uvicorn __PROJECT_SLUG__.app:app --reload
uv run pytest
uv run ruff check .
```

Document OCI authentication, required environment variables, and the first useful browser workflow here.
