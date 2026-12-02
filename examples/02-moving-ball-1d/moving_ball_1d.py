"""Track a ball moving at a known speed along one axis."""

MEASUREMENTS = [1.2, 2.1, 2.9, 4.2]


def main() -> None:
    """Alternate scalar prediction and correction steps."""
    position = 0.0
    uncertainty = 1.0
    speed = 1.0
    process_uncertainty = 0.10
    measurement_uncertainty = 0.25

    for measurement in MEASUREMENTS:
        position += speed
        uncertainty += process_uncertainty
        prediction = position

        gain = uncertainty / (uncertainty + measurement_uncertainty)
        position += gain * (measurement - position)
        uncertainty *= 1.0 - gain
        print(f"prediction={prediction:4.2f} measurement={measurement:4.2f} corrected={position:4.2f}")


if __name__ == "__main__":
    main()
