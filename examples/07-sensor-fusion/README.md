# Sensor-fusion demo

## Prerequisites

Run `uv sync` from the repository root.

## Run

```bash
uv run python examples/07-sensor-fusion/sensor_fusion.py
```

## Expected output

Each step combines a noisy position reading and a more precise velocity
reading into one position-and-velocity estimate.

## Limitation

The sensors are assumed to be synchronized and their errors independent.
