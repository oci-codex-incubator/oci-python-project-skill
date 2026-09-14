# Dashboard format

Choose this format for a browser-facing workflow. The boundary is `src/<package>/app.py` with a FastAPI `app`. Keep routes thin: validate input, invoke an application/service function, and render a response. Templates belong under `src/<package>/templates/`; OCI client construction and calls belong in a service module.

```text
src/<package>/
├── __init__.py
├── app.py
├── config.py
├── services/
└── templates/
```

Protect state-changing routes with the authentication and CSRF approach appropriate to the deployment environment. Do not expose OCI identifiers or error payloads to users unless they are intentionally part of the UI. Add a health endpoint and tests that exercise it and the primary route.
