# Lesson 8: Track nonlinear motion

## By the end, you will be able to

- Recognize when an **[extended Kalman filter](#extended-kalman-filter)** is needed.
- Compute and use a **[Jacobian](#local-linearization)**.
- State the limits of local linearization.

---

## Intuition

The standard Kalman filter expects linear state and sensor models. Quadratic
drag is nonlinear because velocity is multiplied by its magnitude. The
extended Kalman filter keeps the familiar predict-correct structure while
approximating a nonlinear model near the current estimate.

## Extended Kalman filter

Write the nonlinear motion model as a function:

\[
\mathbf{x}^- = f(\mathbf{x})
\]

For one-dimensional motion with quadratic drag:

\[
p^- = p + v\Delta t, \qquad
v^- = v - c\,v|v|\Delta t
\]

The state prediction uses \(f\) directly. Covariance prediction still needs a
matrix, obtained by linearizing \(f\) around the current state.

<div class="quiz" data-answer="nonlinear" data-explanation="The EKF is used here because the drag term multiplies velocity by its magnitude, which is nonlinear.">
  <p>Why does this motion model need an EKF?</p>
  <label><input type="radio" name="l8-why" value="nonlinear"> Its drag term is nonlinear</label>
  <label><input type="radio" name="l8-why" value="missing"> Every measurement is missing</label>
  <label><input type="radio" name="l8-why" value="scalar"> The state has only one value</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

---

## Local linearization

The Jacobian \(\mathbf{F}_k\) contains the partial derivatives of \(f\),
evaluated at the current estimate. It replaces the fixed transition matrix in
covariance prediction:

\[
\mathbf{P}^- = \mathbf{F}_k\mathbf{P}\mathbf{F}_k^T + \mathbf{Q}
\]

For positive velocity in this example:

\[
\mathbf{F}_k =
\begin{bmatrix}
1 & \Delta t \\
0 & 1 - 2c|v|\Delta t
\end{bmatrix}
\]

This approximation is local. Large uncertainty or severe nonlinearity can
make it inaccurate.

## Run the example

```bash
uv run python examples/08-extended-kalman-filter/nonlinear_motion.py
```

The position follows the measurements while the velocity estimate decreases
under drag.

## Exercise

Set `DRAG` to `0.0` and compare the estimated velocity. Then try `0.2` and
observe how a stronger nonlinear prediction changes both the state and
Jacobian.

---

## Checkpoint

<div class="quiz" data-answer="derivatives" data-explanation="A Jacobian collects the partial derivatives that describe the model's local sensitivity to each state value.">
  <p>What information does a Jacobian contain?</p>
  <label><input type="radio" name="l8-jacobian" value="derivatives"> Partial derivatives of the model</label>
  <label><input type="radio" name="l8-jacobian" value="samples"> A history of all measurements</label>
  <label><input type="radio" name="l8-jacobian" value="classes"> Object class labels</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

<div class="quiz" data-answer="local" data-explanation="The EKF approximation is built around the current estimate and may degrade far from that point.">
  <p>What is the central limitation of EKF linearization?</p>
  <label><input type="radio" name="l8-limit" value="local"> It is accurate only locally</label>
  <label><input type="radio" name="l8-limit" value="memory"> It cannot store covariance</label>
  <label><input type="radio" name="l8-limit" value="sensors"> It accepts only one sensor type</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

Prerequisite: [sensor fusion](../07-sensor-fusion/index.md). You have now
completed the core path from scalar estimation to nonlinear tracking.
