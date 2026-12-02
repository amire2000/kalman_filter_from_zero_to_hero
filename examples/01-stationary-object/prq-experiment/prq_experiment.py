"""Compare how process uncertainty changes scalar Kalman-filter response."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

PLOT_PATH = (
    Path(__file__).resolve().parents[3]
    / "docs/modules/01-stationary-object/images/prq-tradeoff.png"
)


def kalman_filter(measurements: np.ndarray, process_noise: float, measurement_noise: float) -> list[float]:
    """Filter scalar measurements with fixed process and measurement noise."""
    estimate = 10.0
    uncertainty = 1.0
    estimates = []

    for measurement in measurements:
        uncertainty += process_noise
        gain = uncertainty / (uncertainty + measurement_noise)
        estimate += gain * (measurement - estimate)
        uncertainty *= 1.0 - gain
        estimates.append(estimate)

    return estimates


def main() -> None:
    """Generate identical measurements and compare three process-noise values."""
    plt.switch_backend("Agg")
    random = np.random.default_rng(42)
    truth = np.concatenate((np.full(50, 10.0), np.full(50, 15.0)))
    measurements = truth + random.normal(0.0, 2.0, len(truth))

    plt.figure(figsize=(10, 5.5))
    plt.plot(truth, linewidth=3, color="black", label="Real altitude")
    plt.scatter(range(len(measurements)), measurements, alpha=0.28, color="gray", label="Sensor")

    for process_noise in (0.01, 1.0, 10.0):
        estimates = kalman_filter(measurements, process_noise, measurement_noise=4.0)
        plt.plot(estimates, label=f"Q={process_noise:g}")

    plt.xlabel("Sample")
    plt.ylabel("Altitude [m]")
    plt.title("Smoothness and Responsiveness as Q Changes")
    plt.legend()
    plt.grid(alpha=0.25)
    plt.tight_layout()
    plt.savefig(PLOT_PATH, dpi=160)
    plt.close()
    print(f"plot={PLOT_PATH}")


if __name__ == "__main__":
    main()
