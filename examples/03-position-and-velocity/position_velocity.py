"""Estimate position and velocity from position measurements."""

import numpy as np

MEASUREMENTS = [0.9, 2.2, 2.8, 4.1, 5.0]


def main() -> None:
    """Run a two-state constant-velocity Kalman filter."""
    state = np.array([0.0, 0.0])
    covariance = np.eye(2) * 10.0
    transition = np.array([[1.0, 1.0], [0.0, 1.0]])
    observation = np.array([[1.0, 0.0]])
    process_noise = np.diag([0.02, 0.02])
    measurement_noise = np.array([[0.25]])

    for measurement in MEASUREMENTS:
        state = transition @ state
        covariance = transition @ covariance @ transition.T + process_noise

        innovation = np.array([measurement]) - observation @ state
        innovation_covariance = observation @ covariance @ observation.T + measurement_noise
        gain = covariance @ observation.T @ np.linalg.inv(innovation_covariance)
        state = state + gain @ innovation
        covariance = (np.eye(2) - gain @ observation) @ covariance
        print(f"measurement={measurement:3.1f} position={state[0]:4.2f} velocity={state[1]:4.2f}")


if __name__ == "__main__":
    main()
