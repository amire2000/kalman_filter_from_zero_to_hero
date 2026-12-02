# Position-and-velocity demo

## Prerequisites

Run `uv sync` from the repository root.

## Run

```bash
uv run python examples/03-position-and-velocity/position_velocity.py
```

## Expected output

The position estimate follows the measurements and the unmeasured velocity
estimate settles near `1.0` unit per step.

## Limitation

The model assumes constant velocity and a one-second time step.
