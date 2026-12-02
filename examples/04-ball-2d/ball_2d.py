"""Track a constant-velocity ball in two dimensions."""

import numpy as np

MEASUREMENTS = [(1.1, 0.4), (1.9, 1.1), (3.2, 1.4), (3.9, 2.1)]


def main() -> None:
    """Run a four-state two-dimensional Kalman filter."""
    state = np.zeros(4)
    covariance = np.eye(4) * 10.0
    transition = np.array(
        [[1.0, 0.0, 1.0, 0.0], [0.0, 1.0, 0.0, 1.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]]
    )
    observation = np.array([[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0]])
    process_noise = np.eye(4) * 0.02
    measurement_noise = np.eye(2) * 0.25

    for measurement in MEASUREMENTS:
        state = transition @ state
        covariance = transition @ covariance @ transition.T + process_noise
        innovation = np.array(measurement) - observation @ state
        innovation_covariance = observation @ covariance @ observation.T + measurement_noise
        gain = covariance @ observation.T @ np.linalg.inv(innovation_covariance)
        state += gain @ innovation
        covariance = (np.eye(4) - gain @ observation) @ covariance
        print(f"measured={measurement} position=({state[0]:4.2f}, {state[1]:4.2f}) velocity=({state[2]:4.2f}, {state[3]:4.2f})")


if __name__ == "__main__":
    main()
