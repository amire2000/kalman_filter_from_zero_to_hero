# Kalman Filter from Zero to Hero

A practical MkDocs course that builds Kalman filtering one tracking problem at
a time, from averaging noisy stationary measurements to an extended Kalman
filter for nonlinear motion.

## Run the site

```bash
uv sync
uv run mkdocs serve
```

## Validate the site

```bash
uv run mkdocs build --strict
```

The eight runnable examples live under `examples/` and follow the same order
as the lessons in `docs/modules/`.
