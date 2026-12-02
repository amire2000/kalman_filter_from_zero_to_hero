# Kalman Filter from Zero to Hero

## Domain model

**State** is the smallest set of values used to describe what is being tracked.

**Estimate** is the filter's current best value for the state.

**Measurement** is a sensor observation that may contain noise.

**Uncertainty** describes how little confidence the filter has in an estimate
or measurement. Scalar lessons use variance and vector lessons use covariance.

**Prediction** advances the estimate with a motion model before new evidence is
used.

**Correction** combines a prediction with a measurement according to their
uncertainties.

**Process noise** represents unmodeled changes in the tracked motion.

**Measurement noise** represents sensor variation.

**Kalman gain** controls how strongly a correction follows the measurement.

**State transition matrix** advances a linear state between time steps.

**Observation matrix** maps a state into the quantities a sensor measures.

**Sensor fusion** corrects one shared state with measurements from different
sensors.

**Extended Kalman filter** locally linearizes nonlinear models with Jacobian
matrices before applying the Kalman correction.
