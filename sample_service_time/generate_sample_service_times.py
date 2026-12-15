"""Generate a reproducible synthetic triangular service-time sample CSV."""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path


def lcg_uniforms(seed: int):
    """Yield deterministic U(0, 1) values using a 32-bit LCG."""
    state = seed & 0xFFFFFFFF
    while True:
        state = (1664525 * state + 1013904223) & 0xFFFFFFFF
        yield state / 4294967296.0


def triangular_sample(u: float, minimum: float, mode: float, maximum: float) -> float:
    """Transform a uniform value into a triangular(minimum, mode, maximum) sample."""
    split = (mode - minimum) / (maximum - minimum)
    if u < split:
        return minimum + math.sqrt(u * (maximum - minimum) * (mode - minimum))
    return maximum - math.sqrt((1.0 - u) * (maximum - minimum) * (maximum - mode))


def generate_samples(count: int, seed: int, minimum: float, mode: float, maximum: float):
    if count < 0:
        raise ValueError("count must be non-negative")
    if not (0 < minimum <= mode <= maximum) or minimum == maximum:
        raise ValueError("Require 0 < minimum <= mode <= maximum and minimum < maximum")

    uniforms = lcg_uniforms(seed)
    return [
        triangular_sample(next(uniforms), minimum, mode, maximum)
        for _ in range(count)
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--count", type=int, default=100, help="number of service-time samples")
    parser.add_argument("--seed", type=int, default=42, help="reproducible random seed")
    parser.add_argument("--min", dest="minimum", type=float, default=2.0, help="minimum minutes")
    parser.add_argument("--mode", type=float, default=3.5, help="most likely minutes")
    parser.add_argument("--max", dest="maximum", type=float, default=6.0, help="maximum minutes")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).with_name("service_times.csv"),
        help="output CSV path",
    )
    args = parser.parse_args()

    samples = generate_samples(args.count, args.seed, args.minimum, args.mode, args.maximum)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["sample_id", "service_time_minutes"])
        for sample_id, value in enumerate(samples, start=1):
            writer.writerow([sample_id, f"{value:.4f}"])

    print(f"Generated {len(samples)} service-time samples: {args.output}")
    if samples:
        print(f"Sample mean: {sum(samples) / len(samples):.4f} minutes")


if __name__ == "__main__":
    main()
