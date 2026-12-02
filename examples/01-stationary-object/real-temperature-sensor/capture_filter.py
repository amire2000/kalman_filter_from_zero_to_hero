"""Capture and filter DS18B20 readings, with a simulation mode for verification."""

import argparse
import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


class ScalarKalmanFilter:
    """Filter one scalar measurement with a random-walk process model."""

    def __init__(self, estimate: float, uncertainty: float, process_noise: float, measurement_noise: float) -> None:
        """Initialize the state and uncertainty values."""
        self.estimate = estimate
        self.uncertainty = uncertainty
        self.process_noise = process_noise
        self.measurement_noise = measurement_noise
        self.gain = 0.0

    def step(self, measurement: float) -> float:
        """Predict and correct the estimate with one measurement."""
        predicted_uncertainty = self.uncertainty + self.process_noise
        self.gain = predicted_uncertainty / (predicted_uncertainty + self.measurement_noise)
        self.estimate += self.gain * (measurement - self.estimate)
        self.uncertainty = (1.0 - self.gain) * predicted_uncertainty
        return self.estimate


def simulate_readings(sample_count: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Generate deterministic readings with a slow temperature change."""
    random = np.random.default_rng(42)
    times = np.arange(sample_count, dtype=float)
    truth = 25.0 + np.clip((times - sample_count * 0.35) * 0.025, 0.0, 1.5)
    measurements = truth + random.normal(0.0, 0.14, sample_count)
    return times, measurements, truth


def capture_serial(port: str, baud: int, sample_count: int) -> tuple[np.ndarray, np.ndarray]:
    """Read timestamp and temperature rows from an ESP32 serial port."""
    import serial

    times = []
    measurements = []
    first_timestamp = None

    with serial.Serial(port, baud, timeout=3) as connection:
        connection.reset_input_buffer()
        while len(measurements) < sample_count:
            line = connection.readline().decode("utf-8", errors="replace").strip()
            if not line or line.startswith("time_ms"):
                continue
            try:
                timestamp_text, temperature_text = line.split(",", maxsplit=1)
                timestamp = int(timestamp_text)
                temperature = float(temperature_text)
            except ValueError:
                print(f"ignored={line}")
                continue

            if first_timestamp is None:
                first_timestamp = timestamp
            times.append((timestamp - first_timestamp) / 1000.0)
            measurements.append(temperature)
            print(f"sample={len(measurements):4d} temperature={temperature:7.3f} °C")

    return np.asarray(times), np.asarray(measurements)


def filter_readings(
    measurements: np.ndarray,
    process_noise: float,
    measurement_noise: float,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Filter measurements and return estimates, gains, and variances."""
    kalman_filter = ScalarKalmanFilter(
        estimate=float(measurements[0]),
        uncertainty=1.0,
        process_noise=process_noise,
        measurement_noise=measurement_noise,
    )
    estimates = []
    gains = []
    variances = []

    for measurement in measurements:
        estimates.append(kalman_filter.step(float(measurement)))
        gains.append(kalman_filter.gain)
        variances.append(kalman_filter.uncertainty)

    return np.asarray(estimates), np.asarray(gains), np.asarray(variances)


def save_results(
    output_dir: Path,
    plot_path: Path,
    times: np.ndarray,
    measurements: np.ndarray,
    estimates: np.ndarray,
    gains: np.ndarray,
    variances: np.ndarray,
    truth: np.ndarray | None,
) -> Path:
    """Save filtered rows and a comparison plot."""
    output_dir.mkdir(parents=True, exist_ok=True)
    csv_path = output_dir / "temperature_filter.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as output_file:
        writer = csv.writer(output_file)
        writer.writerow(("time_s", "temperature_c", "estimate_c", "gain", "variance_c2"))
        writer.writerows(zip(times, measurements, estimates, gains, variances, strict=True))

    plot_path.parent.mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(10, 5.5))
    plt.scatter(times, measurements, alpha=0.35, label="Sensor reading")
    plt.plot(times, estimates, linewidth=2.5, label="Kalman estimate")
    if truth is not None:
        plt.plot(times, truth, "--", linewidth=2, label="Simulated truth")
    plt.xlabel("Time [s]")
    plt.ylabel("Temperature [°C]")
    plt.title("Temperature Sensor Kalman Filter")
    plt.grid(alpha=0.25)
    plt.legend()
    plt.tight_layout()
    plt.savefig(plot_path, dpi=160)
    plt.close()
    return csv_path


def parse_args() -> argparse.Namespace:
    """Parse command-line options and validate the sampling request."""
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--port", help="Serial port such as /dev/ttyUSB0")
    source.add_argument("--simulate", action="store_true", help="Generate deterministic test readings")
    parser.add_argument("--baud", type=int, default=115200)
    parser.add_argument("--samples", type=int, default=120)
    parser.add_argument("--calibration-samples", type=int, default=30)
    parser.add_argument("--process-noise", type=float, default=0.0025)
    parser.add_argument("--output-dir", type=Path, default=Path("outputs/real-temperature-sensor"))
    parser.add_argument("--plot", type=Path)
    args = parser.parse_args()
    if args.samples < 3:
        parser.error("--samples must be at least 3")
    if not 2 <= args.calibration_samples < args.samples:
        parser.error("--calibration-samples must be between 2 and samples - 1")
    if args.process_noise < 0:
        parser.error("--process-noise must be nonnegative")
    return args


def main() -> None:
    """Capture or simulate readings, estimate R, filter them, and save evidence."""
    args = parse_args()
    plt.switch_backend("Agg")

    if args.simulate:
        times, measurements, truth = simulate_readings(args.samples)
    else:
        times, measurements = capture_serial(args.port, args.baud, args.samples)
        truth = None

    measurement_noise = float(np.var(measurements[: args.calibration_samples], ddof=1))
    if measurement_noise <= 0:
        raise ValueError("Calibration variance must be greater than zero")
    estimates, gains, variances = filter_readings(
        measurements,
        process_noise=args.process_noise,
        measurement_noise=measurement_noise,
    )
    plot_path = args.plot or args.output_dir / "temperature_filter.png"
    csv_path = save_results(
        args.output_dir,
        plot_path,
        times,
        measurements,
        estimates,
        gains,
        variances,
        truth,
    )
    print(f"R={measurement_noise:.6f} °C²")
    print(f"csv={csv_path}")
    print(f"plot={plot_path}")


if __name__ == "__main__":
    main()
