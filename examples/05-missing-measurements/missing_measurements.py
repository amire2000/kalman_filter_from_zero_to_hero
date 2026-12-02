"""Track a moving object through missing position measurements."""

import numpy as np

MEASUREMENTS = [1.0, 2.1, None, None, 5.2, 5.9]


def main() -> None:
    """Skip correction when a measurement is unavailable."""
    state = np.array([0.0, 1.0])
    covariance = np.eye(2)
    transition = np.array([[1.0, 1.0], [0.0, 1.0]])
    observation = np.array([[1.0, 0.0]])
    process_noise = np.diag([0.05, 0.02])
    measurement_noise = np.array([[0.25]])

    for measurement in MEASUREMENTS:
        state = transition @ state
        covariance = transition @ covariance @ transition.T + process_noise
        mode = "prediction"

        if measurement is not None:
            innovation = np.array([measurement]) - observation @ state
            innovation_covariance = observation @ covariance @ observation.T + measurement_noise
            gain = covariance @ observation.T @ np.linalg.inv(innovation_covariance)
            state += gain @ innovation
            covariance = (np.eye(2) - gain @ observation) @ covariance
            mode = "corrected"

        print(f"measurement={str(measurement):>4} position={state[0]:4.2f} variance={covariance[0, 0]:.3f} {mode}")


if __name__ == "__main__":
    main()
