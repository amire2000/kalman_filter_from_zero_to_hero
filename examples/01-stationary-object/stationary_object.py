"""Estimate the distance to a stationary wall from noisy measurements."""

from pathlib import Path

import matplotlib.pyplot as plt

MEASUREMENTS = [12.0, 9.0, 11.0, 8.0, 12.0, 9.0, 10.0, 11.0, 8.0, 10.0]
PLOT_PATH = (
    Path(__file__).resolve().parents[2]
    / "docs/modules/01-stationary-object/images/kalman-filter-result.png"
)


def main() -> None:
    """Run the filter, print each update, and save the result plot."""
    plt.switch_backend("Agg")
    x = 6.0
    P = 4.0
    Q = 0.1
    R = 4.0
    estimates = []
    gains = []
    uncertainties = []

    for z in MEASUREMENTS:
        x_pred = x
        P_pred = P + Q
        K = P_pred / (P_pred + R)
        x = x_pred + K * (z - x_pred)
        P = (1.0 - K) * P_pred
        estimates.append(x)
        gains.append(K)
        uncertainties.append(P)
        print(
            f"measurement={z:5.2f} estimate={x:5.2f} "
            f"gain={K:.3f} variance={P:.3f}"
        )

    samples = range(1, len(MEASUREMENTS) + 1)
    plt.figure(figsize=(9, 5))
    plt.plot(samples, MEASUREMENTS, "o--", label="Measurements")
    plt.plot(samples, estimates, "o-", label="Kalman estimate")
    plt.axhline(10.0, linestyle=":", color="tab:green", label="Real distance")
    plt.xlabel("Sample")
    plt.ylabel("Distance [m]")
    plt.title("My First Kalman Filter")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(PLOT_PATH, dpi=160)
    plt.close()
    print(f"plot={PLOT_PATH}")


if __name__ == "__main__":
    main()
