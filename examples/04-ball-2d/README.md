# Two-dimensional ball demo

## Prerequisites

Run `uv sync` from the repository root.

## Run

```bash
uv run python examples/04-ball-2d/ball_2d.py
```

## Expected output

The filter reports x and y position plus x and y velocity. The velocities
settle near `(1.0, 0.5)` units per step.

## Limitation

The x and y axes use the same fixed noise assumptions.
