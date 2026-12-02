# Lesson 5: Track through missing measurements

## By the end, you will be able to

- Perform **[prediction without measurement](#prediction-without-measurement)**.
- Explain why uncertainty grows during a sensor gap.
- Resume correction safely when measurements return.

---

## Intuition

A camera can lose an object behind an obstacle or a radio packet can arrive
late. The tracker still has a motion model, so it can keep producing estimates.
It must also become less confident because no new evidence confirms those
predictions.

## Prediction without measurement

When no measurement is available, run the normal prediction:

\[
\mathbf{x}^- = \mathbf{F}\mathbf{x}, \qquad
\mathbf{P}^- = \mathbf{F}\mathbf{P}\mathbf{F}^T + \mathbf{Q}
\]

Then skip correction. Keep \(\mathbf{x}=\mathbf{x}^-\) and
\(\mathbf{P}=\mathbf{P}^-\) until the next time step. Repeated prediction adds
process uncertainty, so confidence falls naturally during a long gap.

<div class="quiz" data-answer="skip" data-explanation="Without a measurement there is no innovation to apply, so the filter keeps its prediction and covariance.">
  <p>What should the filter do when a measurement is missing?</p>
  <label><input type="radio" name="l5-action" value="zero"> Replace the state with zero</label>
  <label><input type="radio" name="l5-action" value="skip"> Predict and skip correction</label>
  <label><input type="radio" name="l5-action" value="reuse"> Reuse the previous measurement as new data</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

---

## When measurements return

Use the returned measurement in the ordinary correction. The increased
covariance usually creates a larger Kalman gain, allowing fresh evidence to
pull the accumulated prediction back toward the observed object.

## Run the example

```bash
uv run python examples/05-missing-measurements/missing_measurements.py
```

Watch variance grow on the two `None` rows and shrink when position data
returns.

## Exercise

Add two more `None` entries to the gap. Compare the last prediction variance
and the strength of the first correction after the gap.

---

## Checkpoint

<div class="quiz" data-answer="increase" data-explanation="Each prediction adds process uncertainty while no measurement reduces it.">
  <p>What happens to uncertainty across several prediction-only steps?</p>
  <label><input type="radio" name="l5-uncertainty" value="increase"> It increases</label>
  <label><input type="radio" name="l5-uncertainty" value="zero"> It becomes zero</label>
  <label><input type="radio" name="l5-uncertainty" value="freeze"> It must stay fixed</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

<div class="quiz" data-answer="gain" data-explanation="Higher predicted covariance relative to sensor covariance generally increases the Kalman gain.">
  <p>After a long gap, what usually lets the returning measurement have more influence?</p>
  <label><input type="radio" name="l5-return" value="gain"> A larger Kalman gain</label>
  <label><input type="radio" name="l5-return" value="dimension"> A smaller state vector</label>
  <label><input type="radio" name="l5-return" value="time"> A zero time step</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

Prerequisite: [the state transition matrix](../04-ball-2d/index.md).
Next: [track a camera bounding box](../06-camera-bounding-box/index.md).
