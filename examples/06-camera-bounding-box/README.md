# Camera bounding-box demo

## Prerequisites

Run `uv sync` from the repository root.

## Run

```bash
uv run python examples/06-camera-bounding-box/bounding_box.py
```

## Expected output

Each four-value detection `(center_x, center_y, width, height)` produces a
smoothed four-value box while the hidden state also learns four rates.

## Limitation

This demo assumes detections already belong to the same object. It does not
perform object association.
