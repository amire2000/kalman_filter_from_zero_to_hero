"""Smooth a camera bounding box and estimate how it changes."""

import numpy as np

DETECTIONS = [(100.0, 80.0, 40.0, 30.0), (103.0, 81.0, 41.0, 31.0), (107.0, 83.0, 43.0, 31.0)]


def main() -> None:
    """Track box center and size with an eight-value state."""
    state = np.zeros(8)
    state[:4] = DETECTIONS[0]
    covariance = np.eye(8) * 10.0
    transition = np.eye(8)
    transition[:4, 4:] = np.eye(4)
    observation = np.hstack((np.eye(4), np.zeros((4, 4))))
    process_noise = np.eye(8) * 0.05
    measurement_noise = np.eye(4) * 1.0

    for detection in DETECTIONS:
        state = transition @ state
        covariance = transition @ covariance @ transition.T + process_noise
        innovation = np.array(detection) - observation @ state
        innovation_covariance = observation @ covariance @ observation.T + measurement_noise
        gain = covariance @ observation.T @ np.linalg.inv(innovation_covariance)
        state += gain @ innovation
        covariance = (np.eye(8) - gain @ observation) @ covariance
        print(f"detection={detection} filtered=({state[0]:.1f}, {state[1]:.1f}, {state[2]:.1f}, {state[3]:.1f})")


if __name__ == "__main__":
    main()
