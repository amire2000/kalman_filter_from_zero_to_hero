# Moving-ball demo

## Prerequisites

Run `uv sync` from the repository root.

## Run

```bash
uv run python examples/02-moving-ball-1d/moving_ball_1d.py
```

## Expected output

Each line shows a motion prediction followed by a corrected position between
the prediction and noisy measurement.

## Limitation

The example assumes the ball's speed is known and constant.
