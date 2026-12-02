# Lesson 7: Combine multiple sensors

## By the end, you will be able to

- Apply **[sensor fusion](#sensor-fusion)** to one shared state.
- Give each sensor its own observation model and noise covariance.
- Explain why update order matters when sensor timestamps differ.

---

## Intuition

A position sensor and a velocity sensor observe different parts of the same
motion. One filter can hold the shared position-and-velocity state. Each sensor
corrects the state through a mapping that describes what it actually measures.

## Sensor fusion

For \(\mathbf{x}=[p,v]^T\), the two sensor models are:

\[
\mathbf{H}_p = \begin{bmatrix}1 & 0\end{bmatrix}, \qquad
\mathbf{H}_v = \begin{bmatrix}0 & 1\end{bmatrix}
\]

Run one prediction to a measurement time, then apply the ordinary Kalman
correction for each available sensor using its own \(\mathbf{H}\) and
\(\mathbf{R}\). A precise sensor has smaller covariance and usually receives
more influence.

<div class="quiz" data-answer="own" data-explanation="Each sensor needs a mapping and uncertainty that match the quantity and quality it reports.">
  <p>What should differ between a position sensor and velocity sensor update?</p>
  <label><input type="radio" name="l7-model" value="own"> Their observation models and noise covariances</label>
  <label><input type="radio" name="l7-model" value="state"> Their shared state definition</label>
  <label><input type="radio" name="l7-model" value="filter"> The entire filtering algorithm</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

---

## Timing and independence

Measurements should correct the state at their actual timestamps. Predict to
each timestamp before applying its correction. The simple equations also
assume sensor errors are independent unless cross-correlation is modeled.

## Run the example

```bash
uv run python examples/07-sensor-fusion/sensor_fusion.py
```

The velocity sensor has lower variance in this example, so it stabilizes the
velocity component while position readings anchor the location.

## Exercise

Swap the position and velocity noise values passed to `correct`. Predict which
sensor the fused state will follow more closely.

---

## Checkpoint

<div class="quiz" data-answer="smaller" data-explanation="Smaller measurement covariance represents a more precise sensor and generally increases its influence.">
  <p>Which sensor usually receives more weight?</p>
  <label><input type="radio" name="l7-weight" value="smaller"> The sensor with smaller measurement covariance</label>
  <label><input type="radio" name="l7-weight" value="larger"> The sensor with larger measurement covariance</label>
  <label><input type="radio" name="l7-weight" value="later"> Whichever sensor is listed last in the source file</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

<div class="quiz" data-answer="timestamp" data-explanation="The state must first be predicted to the time represented by a measurement before that evidence is applied.">
  <p>What is essential when sensor readings arrive at different times?</p>
  <label><input type="radio" name="l7-time" value="timestamp"> Predict to each measurement timestamp</label>
  <label><input type="radio" name="l7-time" value="discard"> Discard every earlier reading</label>
  <label><input type="radio" name="l7-time" value="average"> Average all sensor values directly</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

Prerequisite: [multivariable filtering](../06-camera-bounding-box/index.md).
Next: [track nonlinear motion with an EKF](../08-extended-kalman-filter/index.md).
