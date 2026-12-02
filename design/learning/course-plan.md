# Course learning plan

- **Created:** 2026-12-02
- **Status:** Accepted
- **Description:** Progress from scalar estimation to nonlinear multivariable tracking through eight practical examples.

## Key decisions

- Use the eight user-provided examples as the course sequence.
- Introduce matrix notation only after prediction and correction are familiar.
- Keep every example deterministic so learners can compare output after edits.
- Use NumPy from Lesson 3 onward to keep matrix code readable.
- Treat Lesson 8 as the capstone and introduce Jacobians only there.

## Course progression

```mermaid
flowchart TD
  S[Scalar estimate] --> PC[Prediction and correction]
  PC --> V[Vector state]
  V --> M[Matrix motion model]
  M --> G[Measurement gaps]
  G --> B[Bounding-box state]
  B --> F[Sensor fusion]
  F --> E[Extended Kalman filter]
```

## Related material

- [Roadmap](../../docs/roadmap.md)
- [Syllabus](../../docs/syllabus.md)
