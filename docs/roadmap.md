# Roadmap

## Final goal

Build a tracker that maintains a useful estimate when measurements are noisy,
temporarily missing, produced by different sensors, or related to the state by
a nonlinear model.

| Lesson | Practical example | Mathematical concept |
| --- | --- | --- |
| [1](modules/01-stationary-object/index.md) | Measure a stationary object | Estimate and uncertainty |
| [2](modules/02-moving-ball-1d/index.md) | Track a moving ball in 1D | Prediction and correction |
| [3](modules/03-position-and-velocity/index.md) | Estimate position and velocity | State vector |
| [4](modules/04-ball-2d/index.md) | Track a ball in 2D | State transition matrix |
| [5](modules/05-missing-measurements/index.md) | Track an object with missing measurements | Prediction without measurement |
| [6](modules/06-camera-bounding-box/index.md) | Track a camera bounding box | Multivariable Kalman filter |
| [7](modules/07-sensor-fusion/index.md) | Combine multiple sensors | Sensor fusion |
| [8](modules/08-extended-kalman-filter/index.md) | Track nonlinear motion | Extended Kalman filter (EKF) |

## Recommended sequence

```mermaid
flowchart LR
  L1[1, Estimate] --> L2[2, Predict and correct]
  L2 --> L3[3, State vector]
  L3 --> L4[4, State transition]
  L4 --> L5[5, Missing data]
  L5 --> L6[6, Bounding box]
  L6 --> L7[7, Sensor fusion]
  L7 --> L8[8, EKF]
```

Run each example before changing its noise values. Record what you expect,
what changed, and whether the filter follows the model or measurement more
strongly.
