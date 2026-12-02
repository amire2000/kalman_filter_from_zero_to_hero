# Lesson 3: Estimate position and velocity

## By the end, you will be able to

- Represent related quantities in a **[state vector](#state-vector)**.
- Read a covariance matrix.
- Explain how position measurements can improve a velocity estimate.

---

## Intuition

Velocity does not need its own sensor. Consecutive position measurements reveal
how quickly position changes. A Kalman filter captures this relationship by
placing position and velocity in one state and preserving their shared
uncertainty.

## State vector

The state becomes a column vector and uncertainty becomes a covariance matrix:

\[
\mathbf{x} = \begin{bmatrix}p \\ v\end{bmatrix}, \qquad
\mathbf{P} = \begin{bmatrix}
\sigma_p^2 & \sigma_{pv} \\
\sigma_{vp} & \sigma_v^2
\end{bmatrix}
\]

Diagonal entries are variances. Off-diagonal entries describe how errors in
position and velocity vary together. Those relationships allow a position
correction to update velocity too.

<div class="quiz" data-answer="two" data-explanation="The state contains position and velocity, so it has two elements even though the sensor measures only position.">
  <p>How many elements are in this state vector?</p>
  <label><input type="radio" name="l3-size" value="one"> One</label>
  <label><input type="radio" name="l3-size" value="two"> Two</label>
  <label><input type="radio" name="l3-size" value="four"> Four</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

---

## Observation model

The position sensor sees only the first state element:

\[
\mathbf{H} = \begin{bmatrix}1 & 0\end{bmatrix}, \qquad
z \approx \mathbf{H}\mathbf{x}
\]

The observation matrix \(\mathbf{H}\) maps the internal state into the value a
sensor is expected to report.

## Run the example

```bash
uv run python examples/03-position-and-velocity/position_velocity.py
```

The example receives position only while its velocity estimate settles near
one unit per step.

## Exercise

Change the measurements so position increases by two units per step. Predict
the new velocity estimate, then run the example.

---

## Checkpoint

<div class="quiz" data-answer="diagonal" data-explanation="Each diagonal covariance entry is the variance of the corresponding state element.">
  <p>Where are individual state variances stored in \(\mathbf{P}\)?</p>
  <label><input type="radio" name="l3-p" value="diagonal"> On the diagonal</label>
  <label><input type="radio" name="l3-p" value="last"> Only in the last column</label>
  <label><input type="radio" name="l3-p" value="outside"> Outside the matrix</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

<div class="quiz" data-answer="mapping" data-explanation="The observation matrix maps the state to the quantity predicted for a particular sensor.">
  <p>What is the role of \(\mathbf{H}\)?</p>
  <label><input type="radio" name="l3-h" value="mapping"> Map state values into measurement space</label>
  <label><input type="radio" name="l3-h" value="time"> Choose the time step</label>
  <label><input type="radio" name="l3-h" value="noise"> Generate random noise</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

Prerequisite: [prediction and correction](../02-moving-ball-1d/index.md).
Next: [extend the state to two-dimensional motion](../04-ball-2d/index.md).
