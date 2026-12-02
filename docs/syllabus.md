# Syllabus

| Lesson | Tracking question | Learner action |
| --- | --- | --- |
| [1. Stationary object](modules/01-stationary-object/index.md) | How can repeated noisy measurements produce one stable estimate? | Update a scalar estimate and uncertainty. |
| [2. Moving ball in 1D](modules/02-moving-ball-1d/index.md) | How does the filter follow motion instead of averaging it away? | Alternate prediction and correction. |
| [3. Position and velocity](modules/03-position-and-velocity/index.md) | How can one measurement update several related quantities? | Track a two-value state vector. |
| [4. Ball in 2D](modules/04-ball-2d/index.md) | How does the same model extend across two axes? | Build and inspect a state transition matrix. |
| [5. Missing measurements](modules/05-missing-measurements/index.md) | What should the tracker do when the sensor is silent? | Predict while skipping correction. |
| [6. Camera bounding box](modules/06-camera-bounding-box/index.md) | How can a tracker smooth position and size together? | Filter a four-variable detection. |
| [7. Multiple sensors](modules/07-sensor-fusion/index.md) | How can sensors measuring different quantities share one estimate? | Apply sensor-specific corrections to one state. |
| [8. Nonlinear motion](modules/08-extended-kalman-filter/index.md) | What changes when the model is nonlinear? | Compute a Jacobian and run an EKF. |
