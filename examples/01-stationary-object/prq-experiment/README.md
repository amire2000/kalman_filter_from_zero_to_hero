# P, R, and Q trade-off experiment

## Prerequisites

Run `uv sync` from the repository root.

## Run

```bash
uv run python examples/01-stationary-object/prq-experiment/prq_experiment.py
```

## Expected output

The command saves `docs/modules/01-stationary-object/images/prq-tradeoff.png`.
The low-\(Q\) filter responds slowly to the altitude step, while the high-\(Q\)
filter responds quickly and follows more sensor noise.

## Limitation

The measurements are simulated with independent Gaussian noise. Real sensors
can also contain bias, drift, outliers, and correlated errors.
