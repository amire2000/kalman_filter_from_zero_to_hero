# Lesson 2: Track a moving ball in 1D

## By the end, you will be able to

- Separate **[prediction](#prediction-and-correction)** from **[correction](#prediction-and-correction)**.
- Explain why process uncertainty grows during prediction.
- Tune the balance between a motion model and a sensor.

---

## Intuition

A stationary estimator would lag behind a moving ball because it treats older
positions as evidence for one fixed location. Tracking adds a motion model.
The filter first predicts where the ball should be, then corrects that
prediction with the new sensor reading.

```mermaid
flowchart LR
  E[Previous estimate] --> P[Predict with motion]
  P --> C[Correct with measurement]
  C --> E
```

## Prediction and correction

For known speed \(v\) and time step \(\Delta t\), the scalar prediction is:

\[
x^- = x + v\Delta t, \qquad P^- = P + Q
\]

\(Q\) is process variance. It admits that real motion may differ from the
model. The correction then uses \(x^-\) and \(P^-\) in the Lesson 1 equations.

<div class="quiz" data-answer="prediction" data-explanation="The motion model is applied during prediction before the measurement is considered.">
  <p>Which step advances the ball using its expected speed?</p>
  <label><input type="radio" name="l2-step" value="prediction"> Prediction</label>
  <label><input type="radio" name="l2-step" value="correction"> Correction</label>
  <label><input type="radio" name="l2-step" value="measurement"> Measurement</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

---

## Run the example

```bash
uv run python examples/02-moving-ball-1d/moving_ball_1d.py
```

Each row exposes the prediction, measurement, and corrected estimate. The
correction normally lies between the first two values.

## Exercise

Change `speed` from `1.0` to `0.5` while leaving the measurements unchanged.
Observe how correction repeatedly pulls an underestimating model forward.

---

## Checkpoint

<div class="quiz" data-answer="grow" data-explanation="Process noise represents uncertainty accumulated while the model advances without new evidence.">
  <p>What should uncertainty do during prediction?</p>
  <label><input type="radio" name="l2-p" value="grow"> Grow by the process variance</label>
  <label><input type="radio" name="l2-p" value="vanish"> Become zero</label>
  <label><input type="radio" name="l2-p" value="measure"> Become the measurement value</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

<div class="quiz" data-answer="model" data-explanation="Smaller process variance claims that the motion model is reliable, so predictions retain more influence.">
  <p>What does a very small process variance communicate?</p>
  <label><input type="radio" name="l2-q" value="model"> Trust the motion model strongly</label>
  <label><input type="radio" name="l2-q" value="sensor"> Ignore the motion model</label>
  <label><input type="radio" name="l2-q" value="stop"> The ball has stopped</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

Prerequisite: [estimate and uncertainty](../01-stationary-object/index.md).
Next: [estimate position and velocity together](../03-position-and-velocity/index.md).
