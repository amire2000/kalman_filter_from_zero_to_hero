# Extended Kalman filter demo

## Prerequisites

Run `uv sync` from the repository root.

## Run

```bash
uv run python examples/08-extended-kalman-filter/nonlinear_motion.py
```

## Expected output

The estimated position follows the measurements while the estimated velocity
decreases under quadratic drag.

## Limitation

The example has one-dimensional motion and a linear position sensor. Its
nonlinearity is entirely in the drag model.
