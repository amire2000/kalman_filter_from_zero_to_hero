# Lesson 1: Scalar estimation of a stationary object

## By the end, you will be able to

- Explain a scalar **[estimate](#prediction-and-correction)** and **[correction](#prediction-and-correction)**.
- Interpret **[estimate, measurement, and process uncertainty](#estimate-measurement-and-process-uncertainty)** as variances \(P\), \(R\), and \(Q\).
- Calculate and interpret the **[Kalman gain](#what-is-the-kalman-gain)**.
- Run a scalar Kalman filter without matrices.

---

## The problem

A robot measures the distance to a stationary wall. The true distance is 10 m,
but its sensor is noisy.

![A robot using a noisy distance sensor to measure a wall 10 meters away](images/sensor-wall.svg)

| Sample | Measurement (m) | True distance (m) |
| ---: | ---: | ---: |
| 1 | 12 | 10 |
| 2 | 9 | 10 |
| 3 | 11 | 10 |
| 4 | 8 | 10 |
| 5 | 12 | 10 |
| 6 | 9 | 10 |
| 7 | 10 | 10 |
| 8 | 11 | 10 |
| 9 | 8 | 10 |
| 10 | 10 | 10 |

These measurements illustrate sensor noise. They are not recorded hardware
data.

![Line chart comparing ten noisy sensor measurements with the stationary wall's constant real distance](images/noisy-distance-sensor.svg)

---

## The basic idea

The Kalman filter combines what the model expects with what the sensor reports.
It repeats three actions for every new measurement:

- **Prediction:** Estimate what the value should be before reading the sensor.
- **Measurement:** Read what the sensor says and account for how noisy that
  sensor is.
- **Correction:** Move the prediction toward the measurement by an amount based
  on how much each source is trusted.

The filter does not automatically trust the prediction or measurement more.
It compares their uncertainties. A confident sensor creates a stronger
correction. A noisy sensor creates a smaller correction.

![The Kalman loop showing the estimate moving through prediction, measurement comparison, and correction before the next cycle](images/kalman-loop.svg)

- **Start.** Use the current best value \(x\) and its uncertainty \(P\).
- **Predict.** Use the model to calculate the expected value \(x_{pred}\) and
  predicted uncertainty \(P_{pred}\).
- **Read the sensor.** Receive the measurement \(z\) and sensor uncertainty
  \(R\).
- **Compare.** Balance the prediction and sensor reading by calculating the
  Kalman gain \(K\).
- **Correct.** Update \(x\) and \(P\), then use them to start the next cycle.

!!! note "Why this loop matters"

    This prediction-correction loop is the heart of every Kalman filter, from a
    simple distance sensor to an aircraft navigation system.

---

## Prediction and correction

Prediction answers, “Where should the value be before I use the new sensor
reading?” For a stationary wall, the prediction is the previous estimate.

Correction does not replace the prediction with the measurement. It moves the
prediction toward the measurement. The Kalman gain \(K\) chooses what fraction
of the difference to move.

The correction equation is:

\[
x_{new}=x_{pred}+K(z-x_{pred})
\]

| Term | Name | Meaning |
| --- | --- | --- |
| \(x_{pred}\) | Predicted estimate | The expected value before using the new measurement |
| \(z\) | Measurement | The value reported by the sensor |
| \(z-x_{pred}\) | Difference or innovation | How far the measurement is from the prediction |
| \(K\) | Kalman gain | The fraction of the difference used for correction |
| \(K(z-x_{pred})\) | Weighted correction | The amount added to the prediction |
| \(x_{new}\) | Corrected estimate | The estimate after prediction and measurement are combined |

### Split the equation into three parts

First, find the difference between the measurement and prediction:

\[
\text{difference}=z-x_{pred}
\]

Second, use the Kalman gain to choose how much of that difference to apply:

\[
\text{correction}=K\times\text{difference}
\]

Third, add the correction to the prediction:

\[
x_{new}=x_{pred}+\text{correction}
\]

### What is the Kalman gain?

The Kalman gain \(K\) is a trust weight calculated from uncertainty. In this
scalar lesson, it normally lies between 0 and 1.

- A gain near 0 keeps the estimate close to the prediction.
- A gain near 1 moves the estimate close to the sensor measurement.
- A gain between 0 and 1 blends the two sources.

The filter calculates the gain from predicted uncertainty \(P_{pred}\) and
sensor uncertainty \(R\):

\[
K=\frac{P_{pred}}{P_{pred}+R}
\]

If predicted uncertainty is large compared with sensor uncertainty, \(K\)
moves toward 1 because the sensor is more trustworthy. If sensor uncertainty
is large, \(K\) moves toward 0 because the prediction is more trustworthy.
The filter therefore derives \(K\) from the two uncertainties instead of
choosing it arbitrarily.

### Understand the equation with values

Imagine that:

- Your prediction is 10 meters.
- Your sensor measures 14 meters.
- You do not completely trust the sensor, and the calculated gain is 0.25.

![A prediction at 10 meters, sensor reading at 14 meters, and corrected estimate at 11 meters](images/prediction-vs-reading.svg)

First calculate the difference between the sensor and prediction:

\[
z-x_{pred}=14-10=4\text{ m}
\]

The gain is \(0.25\), so use one quarter of that difference:

\[
K(z-x_{pred})=0.25\times4=1\text{ m}
\]

Finally, add the 1 m correction to the 10 m prediction:

\[
x_{new}=10+1=11\text{ m}
\]

The corrected estimate remains close to the prediction because the gain says
to trust only 25% of the difference. The filter moves toward the sensor
reading without jumping all the way to 14 m.

| \(K\) | Corrected estimate | Meaning |
| ---: | ---: | --- |
| 0 | 10 | Trust prediction only |
| 0.25 | 11 | Mostly trust prediction |
| 0.5 | 12 | Give both equal weight |
| 0.75 | 13 | Mostly trust measurement |
| 1 | 14 | Trust measurement only |

<div class="quiz" data-answer="eleven" data-explanation="The correction moves one quarter of the 4 m innovation, so the estimate moves from 10 m to 11 m.">
  <p>For a 10 m prediction, 14 m measurement, and \(K=0.25\), what is the corrected estimate?</p>
  <label><input type="radio" name="l1-correction" value="ten"> 10 m</label>
  <label><input type="radio" name="l1-correction" value="eleven"> 11 m</label>
  <label><input type="radio" name="l1-correction" value="fourteen"> 14 m</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

---

## Estimate, measurement, and process uncertainty

The filter keeps three uncertainties separate because each one describes a
different source of doubt.

| Symbol | Uncertainty | What it describes | Where it is used | Units for position |
| --- | --- | --- | --- | --- |
| \(P\) | **Estimate uncertainty** | Confidence in the current estimate | Prediction and correction | m² |
| \(R\) | **Measurement uncertainty** | Noise in the sensor reading | Correction | m² |
| \(Q\) | **Process uncertainty** | Error introduced by an imperfect motion model | Prediction | m² per step |

Variance describes squared uncertainty. Standard deviation is its square root.
A standard deviation of 2 m corresponds to a variance of 4 m².

### \(P\) — Estimate uncertainty

\(P\) describes confidence in the estimated state. A large \(P\) means the
filter is uncertain about its estimate. A small \(P\) means the filter is
confident.

For example, \(P=100\text{ m}^2\) means a standard deviation of 10 m, while
\(P=0.01\text{ m}^2\) means a standard deviation of 0.1 m. Initialize \(P\)
from what you know, then let the filter update it.

---

### \(R\) — Measurement uncertainty

Suppose a stationary sensor returns 8, 12, 10, 7, and 13 m. Their average is
10 m. The illustrative population variance is:

\[
R=\frac{4+4+0+9+9}{5}=5.2\text{ m}^2
\]

For real hardware, record many samples under stable conditions and estimate
\(R\) using `np.var(samples, ddof=1)`. You can alternatively square a
datasheet's zero-mean RMS noise specification. Accuracy and bias describe
different sensor errors and should not be substituted for random-noise
variance.

---

### \(Q\) — Process uncertainty

The process model assumes the wall remains stationary. \(Q\) accounts for
unpredictable changes and model errors between samples. Small \(Q\) means the
filter trusts its model and produces smoother estimates. Large \(Q\) means the
filter expects more change and responds faster to measurements. A suitable
value depends on the model and sampling interval.

<div class="quiz" data-answer="r" data-explanation="R is the variance assigned to measurement noise, so increasing it tells the filter to trust the sensor less.">
  <p>Which variance should increase when the sensor becomes noisier?</p>
  <label><input type="radio" name="l1-variance" value="p"> \(P\)</label>
  <label><input type="radio" name="l1-variance" value="r"> \(R\)</label>
  <label><input type="radio" name="l1-variance" value="q"> \(Q\)</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

Continue with the visual [P, R, and Q deep dive](understanding-p-r-q.md) to see
how the three uncertainties change filter behavior.

Then apply the scalar filter to a
[real ESP32 temperature sensor](practical-sensor-design.md).

---

## The five scalar filter equations

For the scalar random-walk model, the state and measurement models are:

\[
x_k=x_{k-1}+w_k, \qquad z_k=x_k+v_k
\]

| Argument | Meaning |
| --- | --- |
| \(k\) | The current sample or time step |
| \(x_k\) | The object's state at the current step |
| \(x_{k-1}\) | The object's state at the previous step |
| \(w_k\) | Process noise representing an unpredictable state change or model error |
| \(z_k\) | The sensor measurement at the current step |
| \(v_k\) | Measurement noise added by the sensor |

The zero-mean process noise \(w_k\) has variance \(Q\), and the zero-mean
measurement noise \(v_k\) has variance \(R\). Run the following five equations
in order for every sensor reading.

### 1. Predict the state

\[
x_{pred}=x
\]

The wall is stationary, so the best prediction is the previous estimate.

### 2. Predict the uncertainty

\[
P_{pred}=P+Q
\]

Prediction adds process uncertainty because the model may be imperfect.

### 3. Calculate the Kalman gain

\[
K=\frac{P_{pred}}{P_{pred}+R}
\]

The gain balances predicted uncertainty against measurement uncertainty.

### 4. Correct the state

\[
x=x_{pred}+K(z-x_{pred})
\]

The measurement changes the predicted state by the weighted difference.

### 5. Correct the uncertainty

\[
P=(1-K)P_{pred}
\]

The new measurement adds information, so the estimate uncertainty decreases.

A larger \(R\) decreases \(K\), while a larger \(Q\) generally increases
\(K\).

<div class="quiz" data-answer="decrease" data-explanation="A larger R increases the denominator of the gain equation, so K decreases and the measurement has less influence.">
  <p>What happens to \(K\) when \(R\) increases and other values stay fixed?</p>
  <label><input type="radio" name="l1-gain" value="increase"> It increases</label>
  <label><input type="radio" name="l1-gain" value="decrease"> It decreases</label>
  <label><input type="radio" name="l1-gain" value="same"> It stays the same</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

---

## Python laboratory

Run the matching example from the repository root:

```bash
uv run python examples/01-stationary-object/stationary_object.py
```

The script prints the measurement, estimate, Kalman gain, and estimate variance
after every update and saves the following plot.

![Noisy measurements, Kalman estimates, and the real wall distance across ten samples](images/kalman-filter-result.png)

??? example "View the complete runnable example"

    ```python
    --8<-- "examples/01-stationary-object/stationary_object.py"
    ```

---

## Experiments

Change one parameter at a time, predict the effect, and then compare the
printed estimates, gains, and variances.

| Experiment | Change | Expected behavior |
| --- | --- | --- |
| Baseline | `Q=0.1`, `R=4` | Balanced filtering |
| Noisy sensor | `R=100` | Slower correction |
| Accurate sensor | `R=0.01` | Closely follows measurements |
| Uncertain model | `Q=10` | Faster response |
| Stable model | `Q=0.001` | Smoother response |
| Incorrect initial guess | `estimate=30` | Observe convergence |
| Low initial confidence | `uncertainty=100` | Faster initial correction |

## Exercise

Run the baseline, noisy-sensor, and accurate-sensor cases. For each run, record
the first Kalman gain, final estimate, and final variance. Explain which case
trusts the measurements most and point to the gain equation as evidence.

---

## Next lesson

[Track a moving ball in 1D](../02-moving-ball-1d/index.md) using prediction and
correction. The physical prediction becomes
\(position_{new}=position+velocity\,\Delta t\), forming the foundation for
later two-dimensional and bounding-box tracking.
