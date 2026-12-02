"""Track one-dimensional motion with nonlinear drag using an EKF."""

import numpy as np

MEASUREMENTS = [0.9, 2.7, 5.0, 7.6, 10.2]
TIME_STEP = 0.5
DRAG = 0.08


def predict_state(state: np.ndarray) -> np.ndarray:
    """Advance position and velocity with quadratic drag."""
    position, velocity = state
    return np.array([position + velocity * TIME_STEP, velocity - DRAG * velocity * abs(velocity) * TIME_STEP])


def motion_jacobian(state: np.ndarray) -> np.ndarray:
    """Linearize the nonlinear motion model at the current state."""
    velocity = state[1]
    return np.array([[1.0, TIME_STEP], [0.0, 1.0 - 2.0 * DRAG * abs(velocity) * TIME_STEP]])


def main() -> None:
    """Run an extended Kalman filter with a nonlinear prediction."""
    state = np.array([0.0, 6.0])
    covariance = np.eye(2)
    observation = np.array([[1.0, 0.0]])

    for measurement in MEASUREMENTS:
        jacobian = motion_jacobian(state)
        state = predict_state(state)
        covariance = jacobian @ covariance @ jacobian.T + np.diag([0.05, 0.10])

        innovation = np.array([measurement]) - observation @ state
        innovation_covariance = observation @ covariance @ observation.T + np.array([[0.25]])
        gain = covariance @ observation.T @ np.linalg.inv(innovation_covariance)
        state += gain @ innovation
        covariance = (np.eye(2) - gain @ observation) @ covariance
        print(f"measurement={measurement:4.1f} position={state[0]:5.2f} velocity={state[1]:4.2f}")


if __name__ == "__main__":
    main()
