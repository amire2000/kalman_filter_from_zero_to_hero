# Real temperature sensor learning path

- **Created:** 2026-12-02
- **Status:** Accepted
- **Description:** Connect Lesson 1 scalar filtering to a DS18B20 on an ESP32 while preserving a hardware-free verification path.

## Key decisions

- Use the DS18B20 because MicroPython provides its 1-Wire driver without an
  extra firmware library.
- Stream timestamped CSV over USB serial at 1 Hz.
- Estimate \(R\) from a stable initial sample window using sample variance.
- Configure \(Q\) from the expected one-step temperature change and tune it
  against recorded evidence.
- Provide deterministic simulation so the desktop pipeline can be verified
  without claiming simulated values are real sensor data.

## Boundary

```mermaid
flowchart LR
  S[DS18B20] --> E[ESP32 MicroPython]
  E --> U[USB serial CSV]
  U --> C[Calibration and filtering]
  C --> O[CSV and plot evidence]
```

## Related material

- [Practical sensor design](../../docs/modules/01-stationary-object/practical-sensor-design.md)
- [Runnable example](../../examples/01-stationary-object/real-temperature-sensor/README.md)
