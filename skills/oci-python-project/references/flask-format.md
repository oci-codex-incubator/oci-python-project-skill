# Flask format

Use Flask for a small server-rendered browser application or when integrating with an established Flask extension ecosystem. The entry point is `src/<package>/app.py`; routes live in the application boundary, Jinja templates in `templates/`, and static browser resources in `static/`.

Keep routes thin and place OCI operations in `services/`. For state-changing browser routes, document authentication and CSRF protection before implementing them.
