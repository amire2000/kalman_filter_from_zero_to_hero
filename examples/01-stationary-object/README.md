# Stationary-object demo

## Prerequisites

Run `uv sync` from the repository root.

## Run

```bash
uv run python examples/01-stationary-object/stationary_object.py
```

## Expected output

Ten updates move the estimate from `6.0` toward the wall's true distance of
`10.0`. Each row reports the Kalman gain and estimate variance. The script also
creates `docs/modules/01-stationary-object/images/kalman-filter-result.png`.

## Limitation

The wall is assumed to remain stationary, every measurement has the same known
variance, and the values are illustrative rather than recorded hardware data.
The plot uses a non-interactive backend and is saved instead of opening a
desktop window.
