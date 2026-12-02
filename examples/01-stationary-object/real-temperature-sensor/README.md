# Real temperature sensor filter

## Prerequisites

- ESP32 running MicroPython
- DS18B20 temperature sensor
- 4.7 kΩ pull-up resistor between the data wire and 3.3 V
- Sensor data connected to GPIO 4
- Project environment installed with `uv sync`

Copy `esp32_ds18b20.py` to the ESP32 as `main.py`, then reset the board. The
board prints `time_ms,temperature_c` rows over USB serial at 1 Hz.

## Run without hardware

```bash
uv run python examples/01-stationary-object/real-temperature-sensor/capture_filter.py \
  --simulate \
  --samples 120 \
  --calibration-samples 30
```

## Run with hardware

Keep the sensor in a stable environment for the calibration samples, then run:

```bash
uv run python examples/01-stationary-object/real-temperature-sensor/capture_filter.py \
  --port /dev/ttyUSB0 \
  --samples 600 \
  --calibration-samples 120
```

Replace `/dev/ttyUSB0` with the actual serial device.

## Expected output

The command prints the measured \(R\), then saves raw readings, estimates,
gains, and variance to `outputs/real-temperature-sensor/temperature_filter.csv`.
It also saves `temperature_filter.png` in the same folder.

## Limitations

The first calibration samples must represent a stable temperature. MCU heat,
airflow, sunlight, sensor self-heating, timing jitter, and wiring faults can
invalidate the measured noise. The scalar model smooths temperature and does
not estimate sensor bias or rate of change.
