# Streamlit format

Use Streamlit for a data-heavy internal dashboard or a prototype that benefits from a Python-only UI. The entry point is `src/<package>/app.py`, exposed with `streamlit run`. Keep the Streamlit page thin: state and widgets belong there; OCI calls and non-visual behavior belong in `services/`.

Do not use Streamlit for a public, multi-user workflow with complex authorization, an independently consumed API, or browser interactions that need a substantial JavaScript architecture. Document the access boundary and caching behavior in `docs/architecture.md`.
