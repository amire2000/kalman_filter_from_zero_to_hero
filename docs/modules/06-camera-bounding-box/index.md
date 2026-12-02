# Lesson 6: Track a camera bounding box

## By the end, you will be able to

- Design a **[multivariable Kalman filter](#multivariable-kalman-filter)** for a bounding box.
- Distinguish measured variables from hidden rates.
- State the object-association assumption behind a single-object tracker.

---

## Intuition

An object detector reports a new box every frame. The center and size jitter
because the pixels and detector scores change. Filtering all four box values
together smooths the visible rectangle and learns how its position and scale
are changing.

## Multivariable Kalman filter

Use an eight-value state:

\[
\mathbf{x} = [c_x, c_y, w, h, \dot c_x, \dot c_y, \dot w, \dot h]^T
\]

The detector measures the first four values. The transition matrix advances
them with the four hidden rates, while the observation matrix selects the
visible box:

\[
\mathbf{H} = [\mathbf{I}_4 \quad \mathbf{0}_4]
\]

<div class="quiz" data-answer="four" data-explanation="The detector supplies center x, center y, width, and height. Their rates remain hidden state variables.">
  <p>How many state values does the detector measure directly?</p>
  <label><input type="radio" name="l6-measured" value="two"> Two</label>
  <label><input type="radio" name="l6-measured" value="four"> Four</label>
  <label><input type="radio" name="l6-measured" value="eight"> Eight</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

---

## Tracking boundary

The Kalman filter estimates motion after a detection has been assigned to an
object. Deciding whether a new detection belongs to this track is object
association, a separate responsibility in a multi-object tracker.

## Run the example

```bash
uv run python examples/06-camera-bounding-box/bounding_box.py
```

The output shows each raw detection beside its filtered center and size.

## Exercise

Add a fourth detection whose center jumps by 30 pixels. Increase measurement
noise and observe how strongly the tracker resists that jump.

---

## Checkpoint

<div class="quiz" data-answer="rates" data-explanation="Rates predict how center and size change between detector frames.">
  <p>Why keep four hidden rate values?</p>
  <label><input type="radio" name="l6-rates" value="rates"> To predict box changes between frames</label>
  <label><input type="radio" name="l6-rates" value="identity"> To identify the object's class</label>
  <label><input type="radio" name="l6-rates" value="pixels"> To store every image pixel</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

<div class="quiz" data-answer="association" data-explanation="Object association matches detections to tracks before a track-specific Kalman correction is applied.">
  <p>What decides which object produced a detection?</p>
  <label><input type="radio" name="l6-association" value="association"> Object association</label>
  <label><input type="radio" name="l6-association" value="covariance"> Covariance prediction alone</label>
  <label><input type="radio" name="l6-association" value="timestep"> The time step alone</label>
  <button class="quiz-check" type="button">Check answer</button>
  <p class="quiz-result" aria-live="polite"></p>
</div>

Prerequisite: [prediction through missing data](../05-missing-measurements/index.md).
Next: [combine multiple sensors](../07-sensor-fusion/index.md).
