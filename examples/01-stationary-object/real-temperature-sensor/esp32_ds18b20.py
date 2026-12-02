"""Stream DS18B20 temperature readings as CSV from an ESP32 running MicroPython."""

import time

import ds18x20
import onewire
from machine import Pin

DATA_PIN = 4
SAMPLE_PERIOD_MS = 1000


def create_sensor():
    """Create the 1-Wire sensor and return its first discovered ROM address."""
    sensor = ds18x20.DS18X20(onewire.OneWire(Pin(DATA_PIN)))
    devices = sensor.scan()
    if not devices:
        raise RuntimeError("No DS18B20 sensor found on GPIO 4")
    return sensor, devices[0]


def read_temperature(sensor, device):
    """Request one conversion and return the temperature in degrees Celsius."""
    sensor.convert_temp()
    time.sleep_ms(750)
    return sensor.read_temp(device)


def main():
    """Print timestamped readings until the board is reset."""
    sensor, device = create_sensor()
    print("time_ms,temperature_c")

    while True:
        started = time.ticks_ms()
        temperature = read_temperature(sensor, device)
        print(f"{started},{temperature:.4f}")
        remaining = SAMPLE_PERIOD_MS - time.ticks_diff(time.ticks_ms(), started)
        if remaining > 0:
            time.sleep_ms(remaining)


if __name__ == "__main__":
    main()
