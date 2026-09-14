# CLI format

Choose this format for a task initiated by a person, scheduler, or CI system. The boundary is a Typer command group in `src/<package>/cli.py`; put parsing, exit codes, and presentation there. Keep business behavior and OCI calls in importable modules.

```text
src/<package>/
├── __init__.py
├── cli.py
├── config.py
└── services/
```

Expose the command through `[project.scripts]`. Commands should accept explicit options rather than relying on undeclared ambient configuration. Return actionable errors without exposing credentials or raw OCI request data. Write unit tests for the service behavior and command tests for the primary happy path and configuration failure.
