# Missing-measurements demo

## Prerequisites

Run `uv sync` from the repository root.

## Run

```bash
uv run python examples/05-missing-measurements/missing_measurements.py
```

## Expected output

The two `None` rows use prediction only. Position continues moving and its
variance grows until a measurement returns.

## Limitation

The object is expected to keep approximately constant velocity during the gap.
