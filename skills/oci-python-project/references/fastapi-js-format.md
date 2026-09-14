# FastAPI + JavaScript format

Use this format for an interactive browser application with a deliberate HTTP API boundary. The FastAPI entry point is `src/<package>/app.py`; browser JavaScript and CSS belong in `src/<package>/static/`. Keep request validation and API routes at the boundary, then call application/service modules for OCI work.

Start with browser-native JavaScript unless a named component framework has a concrete requirement. If a framework is introduced, pin and document its toolchain and build output in `docs/architecture.md`. Protect state-changing routes with authentication and CSRF measures appropriate to the deployment environment.
