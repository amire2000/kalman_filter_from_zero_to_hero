"""Fuse position and velocity sensors into one state estimate."""

import numpy as np

SENSOR_READINGS = [(1.2, 0.9), (1.9, 1.1), (3.1, 1.0), (4.2, 0.8)]


def correct(state: np.ndarray, covariance: np.ndarray, measurement: float, observation: np.ndarray, noise: float) -> tuple[np.ndarray, np.ndarray]:
    """Correct one state with one scalar sensor reading."""
    innovation = np.array([measurement]) - observation @ state
    innovation_covariance = observation @ covariance @ observation.T + np.array([[noise]])
    gain = covariance @ observation.T @ np.linalg.inv(innovation_covariance)
    state = state + gain @ innovation
    covariance = (np.eye(2) - gain @ observation) @ covariance
    return state, covariance


def main() -> None:
    """Apply position and velocity corrections after each prediction."""
    state = np.array([0.0, 1.0])
    covariance = np.eye(2)
    transition = np.array([[1.0, 1.0], [0.0, 1.0]])

    for position, velocity in SENSOR_READINGS:
        state = transition @ state
        covariance = transition @ covariance @ transition.T + np.eye(2) * 0.03
        state, covariance = correct(state, covariance, position, np.array([[1.0, 0.0]]), 0.36)
        state, covariance = correct(state, covariance, velocity, np.array([[0.0, 1.0]]), 0.04)
        print(f"position_sensor={position:3.1f} velocity_sensor={velocity:3.1f} fused=({state[0]:4.2f}, {state[1]:4.2f})")


if __name__ == "__main__":
    main()
