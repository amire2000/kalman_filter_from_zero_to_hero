# Lesson 4: Track a ball in 2D

## By the end, you will be able to

- Build a **[state transition matrix](#state-transition-matrix)** for two-dimensional motion.
- Predict position and velocity on two axes.
- Identify which matrix entries couple state variables.

---

## Intuition

Two-dimensional tracking repeats the same constant-velocity idea for x and y.
Writing every prediction as a separate equation becomes error-prone. A state
transition matrix records all relationships in one operation.

## State transition matrix

With state \(\mathbf{x}=[x, y, v_x, v_y]^T\) and one-second steps:

\[
\mathbf{F} =
\begin{bmatrix}
1 & 0 & 1 & 0 \\
0 & 1 & 0 & 1 \\
0 & 0 & 1 & 0 \\
0 & 0 & 0 & 1
\end{bmatrix}, \qquad
\mathbf{x}^- = \mathbf{F}\mathbf{x}
\]

The `1` connecting \(v_x\) to \(x\) means x position advances by x velocity.
The equivalent entry connects \(v_y\) to \(y\).

<div class="quiz" data-answer="four" data-explanation="The tracker stores x position, y position, x velocity, and y velocity.">
  <p>How many state elements does this tracker use?</p>
  <label><input type="radio" name="l4-state" value="two"> Two</label>
  <label><input type="radio" name="l4-state" value="four"> Four</label>
  <label><input type="radio" name="l4-state" value="eight"> Eight</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

---

## Covariance prediction

State uncertainty must follow the same transformation:

\[
\mathbf{P}^- = \mathbf{F}\mathbf{P}\mathbf{F}^T + \mathbf{Q}
\]

The transpose on the right keeps the covariance aligned with the transformed
state and preserves its symmetry.

## Run the example

```bash
uv run python examples/04-ball-2d/ball_2d.py
```

The filter reports x and y positions plus the velocity learned on each axis.

## Exercise

Change the time step encoded in the top-right entries of `transition` from
`1.0` to `0.5`. Decide whether the unchanged measurements still agree with
the model.

---

## Checkpoint

<div class="quiz" data-answer="velocity" data-explanation="The off-diagonal entries multiply velocity by the time step and add it to position.">
  <p>Which state quantity advances position during prediction?</p>
  <label><input type="radio" name="l4-advance" value="noise"> Measurement noise</label>
  <label><input type="radio" name="l4-advance" value="velocity"> Velocity</label>
  <label><input type="radio" name="l4-advance" value="gain"> Kalman gain</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

<div class="quiz" data-answer="process" data-explanation="Process covariance represents uncertainty added because the motion model is imperfect.">
  <p>Why is \(\mathbf{Q}\) added during covariance prediction?</p>
  <label><input type="radio" name="l4-q" value="process"> To include motion-model uncertainty</label>
  <label><input type="radio" name="l4-q" value="measure"> To store the latest measurement</label>
  <label><input type="radio" name="l4-q" value="dimension"> To reduce the state dimension</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

Prerequisite: [state vectors](../03-position-and-velocity/index.md).
Next: [keep predicting through missing measurements](../05-missing-measurements/index.md).
