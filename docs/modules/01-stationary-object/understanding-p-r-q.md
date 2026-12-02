# Understanding P, R, and Q

## By the end, you will be able to

- Explain **[variance](#what-is-variance)** as a measure of spread.
- Distinguish **[estimate uncertainty P](#p-estimate-uncertainty)**, **[measurement uncertainty R](#r-measurement-uncertainty)**, and **[process uncertainty Q](#q-process-uncertainty)**.
- Predict **[how changing P, R, or Q affects the filter](#how-p-r-and-q-work-together)**.
- Tune smoothness and responsiveness with a **[runnable experiment](#practical-experiment)**.

These three variables describe different sources of uncertainty. Keeping them
separate lets the filter decide whether its model or sensor deserves more
trust at each step.

| Variable | Represents | Question it answers |
| --- | --- | --- |
| \(P\) | **Estimate uncertainty** | How much confidence does the filter have in its current estimate? |
| \(R\) | **Measurement uncertainty** | How noisy is the sensor? |
| \(Q\) | **Process uncertainty** | How imperfect is the prediction model between samples? |

![Animated flow showing P and Q forming predicted uncertainty, R helping determine the Kalman gain, and the corrected P returning to the next cycle](images/prq-loop.svg)

The animated paths show where each uncertainty enters. \(Q\) is added during
prediction, \(R\) is used when calculating the gain, and \(P\) is updated and
carried into the next cycle.

---

## What is variance?

Imagine two distance sensors measuring a stationary wall exactly 10 meters
away.

| Sample | Sensor A (m) | Sensor B (m) |
| ---: | ---: | ---: |
| 1 | 9.8 | 8 |
| 2 | 10.2 | 12 |
| 3 | 10.0 | 10 |
| 4 | 9.9 | 7 |
| 5 | 10.1 | 13 |
| **Average** | **10** | **10** |

Both sensors have the same average, but Sensor A is more consistent.

![Animated comparison of tightly clustered Sensor A measurements and widely spread Sensor B measurements](images/variance-comparison.svg)

Variance measures how far values spread around their average:

\[
\sigma^2=\frac{1}{N}\sum_{i=1}^{N}(z_i-\bar z)^2
\]

| Argument | Meaning |
| --- | --- |
| \(N\) | Number of measurements |
| \(z_i\) | Measurement at sample \(i\) |
| \(\bar z\) | Average measurement |
| \(z_i-\bar z\) | Measurement error relative to the average |
| \(\sigma^2\) | Population variance |

For Sensor B, the squared errors are:

| Measurement | Error from average | Squared error |
| ---: | ---: | ---: |
| 8 | −2 | 4 |
| 12 | 2 | 4 |
| 10 | 0 | 0 |
| 7 | −3 | 9 |
| 13 | 3 | 9 |
| **Total** |  | **26** |

\[
\sigma^2=\frac{26}{5}=5.2\text{ m}^2
\]

Standard deviation is the square root of variance:

\[
\sigma=\sqrt{5.2}=2.28\text{ m}
\]

### What is standard deviation?

Standard deviation \(\sigma\) describes the typical distance between a value
and the average. It is easier to interpret than variance because it uses the
same unit as the original measurement. Distance variance is measured in m²,
while distance standard deviation is measured in meters.

For a normal distribution, about 68% of values fall between
\(\mu-\sigma\) and \(\mu+\sigma\). Move the slider or start the animation to
see how a larger \(\sigma\) spreads the curve and increases variance.

<div class="variance-demo" data-variance-demo>
  <div class="variance-demo__controls">
    <p class="variance-demo__formula">Variance = σ²</p>
    <p class="variance-demo__result" aria-live="polite">
      σ = <span data-sigma-output>1.4</span> m,
      variance = <span data-variance-output>1.96</span> m²
    </p>
    <label class="variance-demo__control-label" for="standard-deviation-slider">
      <span>Standard deviation σ</span>
      <span><span data-sigma-output>1.4</span> m</span>
    </label>
    <input
      class="variance-demo__slider"
      id="standard-deviation-slider"
      data-variance-slider
      type="range"
      min="0.5"
      max="2.8"
      step="0.1"
      value="1.4"
    >
    <button class="variance-demo__toggle" data-variance-toggle type="button" aria-pressed="false">
      Animate σ
    </button>
  </div>
  <div class="variance-demo__chart">
    <svg viewBox="0 0 600 300" role="img" aria-label="Normal distribution with the region within one standard deviation shaded">
      <line class="variance-demo__axis" x1="54" y1="235" x2="546" y2="235"></line>
      <line class="variance-demo__guide" x1="300" y1="42" x2="300" y2="235"></line>
      <path class="variance-demo__area" data-standard-area></path>
      <path class="variance-demo__curve" data-normal-curve></path>
      <line class="variance-demo__bound" data-low-bound y1="78" y2="235"></line>
      <line class="variance-demo__bound" data-high-bound y1="78" y2="235"></line>
      <line class="variance-demo__mean" x1="300" y1="52" x2="300" y2="235"></line>
      <text class="variance-demo__label" data-low-label y="260" text-anchor="middle">−σ</text>
      <text class="variance-demo__label" x="300" y="282" text-anchor="middle">mean μ</text>
      <text class="variance-demo__label" data-high-label y="260" text-anchor="middle">+σ</text>
      <text class="variance-demo__axis-label" x="16" y="150" text-anchor="middle" transform="rotate(-90 16 150)">Relative density</text>
    </svg>
    <p class="variance-demo__caption">The shaded region contains about 68% of a normal distribution.</p>
  </div>
</div>

Standard deviation is not a guaranteed maximum error. Values can fall farther
than one standard deviation from the average.

| Sensor | Variance | Standard deviation |
| --- | ---: | ---: |
| A | 0.02 m² | 0.14 m |
| B | 5.20 m² | 2.28 m |

!!! note "Precision and accuracy"

    Small variance means the readings are precise. It does not prove that they
    are accurate because every reading could share the same bias.

<div class="quiz" data-answer="a" data-explanation="Sensor A has the tighter cluster, so its measurements have smaller variance.">
  <p>Which sensor has smaller measurement variance?</p>
  <label><input type="radio" name="prq-variance" value="a"> Sensor A</label>
  <label><input type="radio" name="prq-variance" value="b"> Sensor B</label>
  <label><input type="radio" name="prq-variance" value="same"> They have the same variance because their averages match</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

---

## R — Measurement uncertainty

\(R\) describes random noise in the sensor measurement. A barometer can report
slightly different altitudes even while a drone remains still.

### Estimate R from sensor data

1. Keep the sensor and measured object stationary.
2. Collect many measurements under representative conditions.
3. Calculate the sample variance.
4. Use that result as an initial \(R\) value.

```python
import numpy as np

measurements = [8, 12, 10, 7, 13]
R = np.var(measurements, ddof=1)
print(f"R = {R:.2f}")
```

| \(R\) | Filter behavior |
| --- | --- |
| Small | Trust the sensor more |
| Large | Trust the prediction more |
| Very large | Almost ignore the sensor |
| Zero | Treat the measurement as ideally perfect |

\(R\) is normally configured before the filter runs. Advanced filters can
adapt it when sensor quality changes.

<div class="quiz" data-answer="prediction" data-explanation="Large R tells the filter that the measurement is noisy, so the prediction receives more weight.">
  <p>What receives more trust when \(R\) becomes large?</p>
  <label><input type="radio" name="prq-r" value="sensor"> The sensor</label>
  <label><input type="radio" name="prq-r" value="prediction"> The prediction</label>
  <label><input type="radio" name="prq-r" value="neither"> Neither source</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

---

## P — Estimate uncertainty

\(P\) represents uncertainty in the filter's own estimate. Two filters can
both estimate 10 m while having very different confidence in that value.

\[
P=\sigma_{estimate}^2
\]

| Estimate | Standard deviation | \(P\) | Interpretation |
| ---: | ---: | ---: | --- |
| 10 m | 0.1 m | 0.01 m² | Very confident |
| 10 m | 1 m | 1 m² | Moderately confident |
| 10 m | 2 m | 4 m² | Uncertain |
| 10 m | 5 m | 25 m² | Very uncertain |

Initialize \(P\) from what is known about the starting state:

```python
x = 10.0
P = 100.0  # Standard deviation is 10 m, so initial confidence is low.
```

After initialization, the filter manages \(P\). Prediction adds process
uncertainty, and correction removes uncertainty after receiving information:

\[
P_{pred}=P+Q
\]

\[
P_{new}=(1-K)P_{pred}
\]

With nonzero \(Q\), repeated measurements usually lead to a nonzero steady
uncertainty instead of driving \(P\) all the way to zero.

<div class="quiz" data-answer="large" data-explanation="Large P means the filter has low confidence in its current estimate.">
  <p>Which value represents an uncertain estimate?</p>
  <label><input type="radio" name="prq-p" value="small"> Small \(P\)</label>
  <label><input type="radio" name="prq-p" value="large"> Large \(P\)</label>
  <label><input type="radio" name="prq-p" value="zero-r"> Zero \(R\)</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

---

## Q — Process uncertainty

\(Q\) describes uncertainty introduced by imperfections in the prediction
model. Imagine predicting a robot that should move at a constant 2 m/s:

\[
x_{new}=x+v\Delta t
\]

| Time | 0 s | 1 s | 2 s | 3 s |
| --- | ---: | ---: | ---: | ---: |
| Prediction | 0 m | 2 m | 4 m | 6 m |
| Reality | 0 m | 1.8 m | 4.3 m | 5.6 m |

Friction, wind, slopes, and motor disturbances make real motion differ from
the model. \(Q\) represents the variance of those unpredictable process
disturbances per prediction step.

Suppose \(P=2\text{ m}^2\):

| Model | \(Q\) | Predicted uncertainty \(P+Q\) |
| --- | ---: | ---: |
| Reliable | 0.1 m² | 2.1 m² |
| Unreliable | 5 m² | 7 m² |

| Physical system | Relative \(Q\) | Reason |
| --- | --- | --- |
| Stationary wall | Very small | Position should not change |
| Train at constant speed | Small | Motion is predictable |
| Moving ground robot | Medium | Velocity changes |
| Hovering drone | Medium | Wind introduces disturbances |
| Maneuvering drone | Large | Motion changes quickly |

These are qualitative examples. \(Q\) depends on the model, units, sampling
interval, physical knowledge, and experimental evidence.

---

## How P, R, and Q work together

For a scalar direct measurement:

\[
K=\frac{P_{pred}}{P_{pred}+R}
\]

| Parameter change | Effect on \(K\) | Result |
| --- | --- | --- |
| Increase \(P\) | Increases | Trust the sensor more |
| Increase \(R\) | Decreases | Trust the prediction more |
| Increase \(Q\) | Increases through \(P_{pred}\) | Respond faster to measurements |
| Decrease \(Q\) | Decreases through \(P_{pred}\) | Produce a smoother estimate |

The trade-off is between **smoothness** and **responsiveness**. A filter that
assumes a stable process can reject more sensor noise. A filter that expects
rapid changes reacts sooner when the real state moves.

<div class="quiz" data-answer="high-q" data-explanation="Larger Q raises predicted uncertainty and the gain, which makes the filter respond faster to measurements.">
  <p>Which setting responds fastest to a sudden real change?</p>
  <label><input type="radio" name="prq-q" value="low-q"> Very small \(Q\)</label>
  <label><input type="radio" name="prq-q" value="high-q"> Larger \(Q\)</label>
  <label><input type="radio" name="prq-q" value="high-r"> Very large \(R\)</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

---

## Practical experiment

The experiment simulates an altitude step from 10 m to 15 m. Three filters
receive the same noisy measurements and differ only in \(Q\).

| Filter | \(Q\) | \(R\) | Expected behavior |
| --- | ---: | ---: | --- |
| A | 0.01 | 4 | Smooth but slow |
| B | 1 | 4 | Balanced |
| C | 10 | 4 | Fast but noisy |

Run it from the repository root:

```bash
uv run python examples/01-stationary-object/prq-experiment/prq_experiment.py
```

![Three Kalman filters showing the smoothness and responsiveness trade-off as Q changes](images/prq-tradeoff.png)

The low-\(Q\) line changes slowly after the real altitude step. The high-\(Q\)
line reacts quickly but follows more measurement noise.

??? example "View the runnable experiment"

    ```python
    --8<-- "examples/01-stationary-object/prq-experiment/prq_experiment.py"
    ```

---

## Summary cheat sheet

| Property | \(P\) | \(R\) | \(Q\) |
| --- | --- | --- | --- |
| Describes | Estimate | Sensor | Process model |
| Small value | Confident estimate | Precise sensor | Reliable model |
| Large value | Uncertain estimate | Noisy sensor | Unreliable model |
| Selected initially | Yes | Yes | Yes |
| Updated by the basic filter | Yes | No | No |
| Scalar position units | m² | m² | m² per step |

!!! note "Remember"

    \(R\) is uncertainty from the sensor. \(Q\) is uncertainty from the
    process model. \(P\) is uncertainty accumulated and managed by the filter.

When the filter moves from a scalar state to position and velocity, \(P\) and
\(Q\) become covariance matrices. \(R\) also becomes a covariance matrix when
the sensor measures several variables.

Return to the [Lesson 1 overview](index.md), or continue to
[Lesson 2](../02-moving-ball-1d/index.md) to add motion prediction.
