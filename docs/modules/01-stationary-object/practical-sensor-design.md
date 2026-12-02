# Practical design with a real temperature sensor

## By the end, you will be able to

- Build a **[real sensor pipeline](#hardware-pipeline)** from a DS18B20 to a scalar Kalman filter.
- **[Measure R](#measure-r-from-stable-sensor-data)** from stable hardware samples.
- Select and tune **[process uncertainty Q](#choose-q-from-the-physical-process)** from expected temperature changes.
- **[Validate the filter](#validate-with-recorded-evidence)** using saved readings, estimates, gains, variance, and plots.

This lab turns the stationary-object equations into an end-to-end sensor design.
An ESP32 reads a DS18B20 temperature sensor and streams CSV rows over USB.
Ubuntu records the readings, estimates measurement variance, runs the filter,
and saves evidence for tuning.

| Requirement | Design value |
| --- | --- |
| Sampling rate | 1 Hz |
| State | Temperature in °C |
| Sensor | DS18B20 on an ESP32 |
| Process model | Slowly changing temperature |
| Measurement model | Sensor reads temperature directly |
| Objective | Reduce random noise without hiding real temperature changes |

---

## Hardware pipeline

![A real temperature sensor pipeline from environment through DS18B20, ESP32, USB calibration, and Kalman filtering](images/real-sensor-pipeline.svg)

The workflow separates responsibilities. The ESP32 produces timestamped raw
measurements. The desktop program records those measurements, estimates \(R\)
from a stable interval, applies the filter, and saves results for inspection.

| DS18B20 connection | ESP32 connection |
| --- | --- |
| VDD | 3.3 V |
| GND | GND |
| DQ data | GPIO 4 |
| Pull-up resistor | 4.7 kΩ between DQ and 3.3 V |

Power off the board before changing the wiring. Keep the sensor away from the
ESP32 voltage regulator, direct sunlight, moving air, and other heat sources
during calibration.

---

## Engineering workflow

| Step | Task | Evidence produced |
| ---: | --- | --- |
| 1 | Define the state | Temperature \(x\) in °C |
| 2 | Define the process model | Random-walk prediction |
| 3 | Define the measurement model | Direct temperature measurement |
| 4 | Characterize the stable sensor | Measured \(R\) |
| 5 | Characterize expected process changes | Initial \(Q\) |
| 6 | Initialize the filter | \(x_0\) and \(P_0\) |
| 7 | Record and filter | CSV rows and plot |
| 8 | Validate and tune | Noise reduction and response time |
| 9 | Deploy | Fixed configuration with recorded rationale |

### State and models

The state is temperature, \(x=T\). A slowly changing environment can use a
scalar random-walk process model:

\[
x_k=x_{k-1}+w_k
\]

The sensor measures temperature directly:

\[
z_k=x_k+v_k
\]

| Variable | Meaning | Unit |
| --- | --- | --- |
| \(x\) | Estimated temperature | °C |
| \(z\) | Measured temperature | °C |
| \(P\) | Estimate uncertainty | °C² |
| \(Q\) | Process uncertainty per sample | °C² |
| \(R\) | Measurement uncertainty | °C² |

The basic model assumes that process noise \(w_k\) and measurement noise
\(v_k\) are zero-mean and independent.

<div class="quiz" data-answer="temperature" data-explanation="This scalar filter stores one state value, the estimated temperature.">
  <p>What is the state in this design?</p>
  <label><input type="radio" name="sensor-state" value="temperature"> Temperature</label>
  <label><input type="radio" name="sensor-state" value="noise"> Sensor noise</label>
  <label><input type="radio" name="sensor-state" value="time"> Sampling time</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

---

## Stream readings from the ESP32

Install MicroPython on the ESP32, copy
`examples/01-stationary-object/real-temperature-sensor/esp32_ds18b20.py` to the
board as `main.py`, and reset it. The program prints one CSV row per second.

??? example "View the ESP32 MicroPython program"

    ```python
    --8<-- "examples/01-stationary-object/real-temperature-sensor/esp32_ds18b20.py"
    ```

The serial stream begins with a header and then reports readings:

```text
time_ms,temperature_c
1842,25.1875
2843,25.1250
3844,25.1875
```

The DS18B20 conversion takes most of a one-second sampling interval. If the
requested rate changes, verify that the sensor conversion and serial transfer
finish before the next sample is due.

---

## Measure R from stable sensor data

Leave the sensor in a thermally stable environment and allow it to settle.
Record enough samples to represent normal short-term noise. The example command
uses 120 calibration readings from a 600-sample run.

\[
R=\operatorname{var}(z_{stable})
\]

Use sample variance for a finite hardware dataset:

```python
R = np.var(stable_measurements, ddof=1)
```

This estimates random short-term noise under the test conditions. It does not
measure absolute accuracy, constant bias, long-term drift, or noise introduced
by a different mounting or airflow condition.

| Observation | Action |
| --- | --- |
| Stable mean and stable variance | Use the measured variance as the initial \(R\) |
| Mean continues drifting | Wait longer or improve thermal isolation |
| Periodic spikes | Inspect power, wiring, conversion errors, and interference |
| Variance changes with conditions | Characterize each relevant operating condition |

<div class="quiz" data-answer="stable" data-explanation="R should characterize sensor noise while the physical temperature is stable, so real temperature changes are not counted as measurement noise.">
  <p>Which data should be used to estimate \(R\)?</p>
  <label><input type="radio" name="sensor-r" value="stable"> Stable-temperature readings</label>
  <label><input type="radio" name="sensor-r" value="heating"> Readings while rapidly heating the sensor</label>
  <label><input type="radio" name="sensor-r" value="filtered"> Previously filtered estimates only</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

---

## Choose Q from the physical process

\(Q\) represents temperature changes that the random-walk model cannot
predict. A closed room changes slowly. A sensor moved near a heater changes
quickly.

If the standard deviation of unpredictable one-second temperature change is
assumed to be 0.05 °C:

\[
Q=0.05^2=0.0025\text{ °C}^2
\]

This value is a model assumption and must be tuned against recorded evidence.
It does not come from the sensor's noise specification. Consecutive raw reading
differences contain both process change and measurement noise, so their
variance should not be copied directly into \(Q\).

| \(Q\) choice | Expected behavior |
| --- | --- |
| Too small | Very smooth estimate that lags real temperature changes |
| Appropriate | Reduces noise while following meaningful changes |
| Too large | Fast estimate that passes more sensor noise |

<div class="quiz" data-answer="q" data-explanation="Q represents uncertainty in the process model, including real changes the random-walk model cannot predict.">
  <p>Which value should increase when the environment can change rapidly?</p>
  <label><input type="radio" name="sensor-q" value="p"> \(P_0\)</label>
  <label><input type="radio" name="sensor-q" value="q"> \(Q\)</label>
  <label><input type="radio" name="sensor-q" value="r"> \(R\)</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

---

## First filter update

Use these illustrative starting values after the hardware calibration:

| Parameter | Example value |
| --- | ---: |
| \(x_0\) | 24 °C |
| \(P_0\) | 1 °C² |
| \(Q\) | 0.0025 °C² |
| \(R\) | 0.02 °C² |
| Sampling interval | 1 s |

For the first measurement \(z=25.2\text{ °C}\):

\[
x^-=24
\]

\[
P^-=P+Q=1.0025
\]

\[
K=\frac{P^-}{P^-+R}=0.98044
\]

\[
x=x^-+K(z-x^-)=25.1765
\]

\[
P=(1-K)P^-=0.01961
\]

The first gain is high because the initial estimate uncertainty is much larger
than the measurement uncertainty. Later gains decrease as the filter gains
confidence.

---

## Run the complete filter

The desktop program can consume the ESP32 stream or generate deterministic
readings for hardware-free verification.

### Verify without hardware

```bash
uv run python examples/01-stationary-object/real-temperature-sensor/capture_filter.py \
  --simulate \
  --samples 120 \
  --calibration-samples 30 \
  --plot docs/modules/01-stationary-object/images/real-sensor-filter.png
```

![Simulated temperature sensor readings, scalar Kalman estimate, and simulated truth](images/real-sensor-filter.png)

The dashed line is available only in simulation because real sensor runs do
not reveal the true temperature automatically.

### Record real hardware

```bash
uv run python examples/01-stationary-object/real-temperature-sensor/capture_filter.py \
  --port /dev/ttyUSB0 \
  --samples 600 \
  --calibration-samples 120
```

Replace `/dev/ttyUSB0` with the actual device. Keep the sensor stable during
the calibration window, then introduce a controlled temperature change.

??? example "View the desktop capture and filter program"

    ```python
    --8<-- "examples/01-stationary-object/real-temperature-sensor/capture_filter.py"
    ```

---

## Validate with recorded evidence

The program saves raw measurements, filtered estimates, Kalman gain, and
estimate variance in `temperature_filter.csv`. Use the same recording to
compare candidate \(Q\) values so only one factor changes.

| Check | Evidence | Failure indication |
| --- | --- | --- |
| Stable noise reduction | Estimate varies less than raw readings | Estimate is as noisy as the sensor |
| Response to real change | Estimate follows a controlled temperature change | Excessive delay or no response |
| Gain behavior | Gain settles after initial samples | Gain is invalid or unexpectedly fixed |
| Calibration validity | Stable window has no real temperature trend | \(R\) includes process change |
| Repetition | Similar result across repeated trials | Mounting or environment dominates the result |

<div class="quiz" data-answer="independent" data-explanation="Tuning and validation on separate recordings gives stronger evidence that the chosen values generalize beyond one dataset.">
  <p>Which validation approach gives the strongest evidence?</p>
  <label><input type="radio" name="sensor-validation" value="same"> Tune and report only the same recording</label>
  <label><input type="radio" name="sensor-validation" value="independent"> Tune on one recording and validate on another</label>
  <label><input type="radio" name="sensor-validation" value="visual"> Choose values only because the plot looks smooth</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

---

## Read sensor specifications carefully

Translate a specification only when its statistical meaning is clear.

| Datasheet specification | Relationship to \(R\) |
| --- | --- |
| Zero-mean RMS noise | Square it |
| Standard deviation | Square it |
| Variance | Use directly |
| White-noise density \(N\) over bandwidth \(B\) | Use \(N^2B\) when the assumptions and effective bandwidth are valid |
| Quantization step \(d\) | Add \(d^2/12\) when uniform quantization error is a valid model |
| Absolute accuracy, offset, or drift | Do not treat it as random measurement variance |

Verify units, operating mode, oversampling, internal filtering, bandwidth, and
sample rate against the exact sensor datasheet revision. Internal filtering can
reduce apparent variance while adding latency and correlation.

### Accuracy and noise are different

Suppose the real temperature is 25 °C:

| Property | Sensor A | Sensor B |
| --- | --- | --- |
| Measurements | 26, 26.1, 25.9, 26 | 24, 26, 24.5, 25.5 |
| Mean | 26 | 25 |
| Bias | +1 | 0 |
| Population variance | 0.005 | 0.625 |

Sensor A is precise but biased and needs calibration. Sensor B is unbiased in
this example but noisy and benefits from filtering. A basic scalar Kalman
filter cannot discover and remove an unknown constant bias by itself.

---

## Summary

- \(R\) comes from sensor noise measured under stable, representative conditions.
- \(Q\) comes from uncertainty in the physical process model and is tuned with recorded evidence.
- \(P_0\) expresses initial confidence, then the filter updates \(P\) automatically.
- Save raw readings and filter outputs so every tuning decision can be reproduced.
- Validate on an independent recording before deploying the chosen values.

Return to the [Lesson 1 overview](index.md), review the
[P, R, and Q deep dive](understanding-p-r-q.md), or continue to
[Lesson 2](../02-moving-ball-1d/index.md) to estimate motion.
