"""Arrival process model (S3): Poisson process with exponential inter-arrival times."""

from __future__ import annotations

import random
import math
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class CarArrival:
    """Represents a generated car arrival timestamp."""

    car_id: int
    arrival_time: float
    interarrival_time: float


def generate_interarrival_times(
    arrival_rate: float,
    sim_duration: float,
    seed: int | None = None,
) -> list[float]:
    """Generate exponential inter-arrival times (minutes) covering [0, sim_duration)."""
    if not math.isfinite(arrival_rate) or arrival_rate <= 0:
        raise ValueError("arrival_rate must be finite and > 0.")
    if not math.isfinite(sim_duration) or sim_duration <= 0:
        raise ValueError("sim_duration must be finite and > 0.")

    rng = random.Random(seed)
    interarrivals: list[float] = []
    elapsed = 0.0
    while True:
        gap = rng.expovariate(arrival_rate)
        elapsed += gap
        if elapsed >= sim_duration:
            break
        interarrivals.append(gap)
    return interarrivals


class ArrivalModel:
    """Generates Poisson car arrivals using exponential inter-arrival times in minutes."""

    def __init__(self, arrival_rate: float, seed: int | None = None) -> None:
        if not math.isfinite(arrival_rate) or arrival_rate <= 0:
            raise ValueError("arrival_rate must be finite and strictly positive (cars/minute).")
        self.arrival_rate = float(arrival_rate)
        self._rng = random.Random(seed)

    def next_interarrival(self) -> float:
        """Sample the next inter-arrival time from Exp(arrival_rate)."""
        return self._rng.expovariate(self.arrival_rate)

    def generate_arrivals(self, sim_duration: float) -> list[CarArrival]:
        """Generate all car arrivals occurring strictly before sim_duration."""
        if not math.isfinite(sim_duration) or sim_duration <= 0:
            raise ValueError("sim_duration must be finite and strictly positive (minutes).")

        arrivals: list[CarArrival] = []
        current_time = 0.0
        car_id = 1
        while True:
            gap = self.next_interarrival()
            current_time += gap
            if current_time >= sim_duration:
                break
            arrivals.append(
                CarArrival(
                    car_id=car_id,
                    arrival_time=current_time,
                    interarrival_time=gap,
                )
            )
            car_id += 1
        return arrivals

    @staticmethod
    def summarize_arrivals(arrivals: Iterable[CarArrival], sim_duration: float) -> dict[str, float]:
        """Return empirical summary statistics for generated arrivals."""
        items = list(arrivals)
        count = len(items)
        if count == 0:
            return {
                "total_arrivals": 0,
                "empirical_rate_per_min": 0.0,
                "mean_interarrival": 0.0,
                "min_interarrival": 0.0,
                "max_interarrival": 0.0,
            }
        gaps = [item.interarrival_time for item in items]
        return {
            "total_arrivals": count,
            "empirical_rate_per_min": count / sim_duration,
            "mean_interarrival": sum(gaps) / count,
            "min_interarrival": min(gaps),
            "max_interarrival": max(gaps),
        }
