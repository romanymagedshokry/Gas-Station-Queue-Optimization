"""Service-Time Model (S4): Triangular service duration in minutes.

The model is intentionally independent of Flask and the web interface.  S2 can
reuse one ServiceTimeModel instance for a stream of customer service times.
"""

from __future__ import annotations

import math
import random


def sample_service_time(
    min_time: float,
    mode_time: float,
    max_time: float,
    seed: int | None = None,
) -> float:
    """Return one Triangular(min_time, mode_time, max_time) sample in minutes.

    A supplied seed makes this single call reproducible.  For a sequence of
    samples, create one ServiceTimeModel and call sample()/sample_many() so the
    random stream advances rather than restarting for every customer.
    """
    return ServiceTimeModel(min_time, mode_time, max_time, seed=seed).sample()


def generate_service_time(
    min_service: float,
    mode_service: float,
    max_service: float,
    seed: int | None = None,
) -> float:
    """Backward-compatible alias for generating one service duration."""
    return sample_service_time(min_service, mode_service, max_service, seed=seed)


class ServiceTimeModel:
    """Independent fueling-duration generator using a Triangular distribution."""

    def __init__(
        self,
        min_service: float,
        mode_service: float,
        max_service: float,
        seed: int | None = None,
    ) -> None:
        values = (min_service, mode_service, max_service)
        names = ("min_service", "mode_service", "max_service")
        for name, value in zip(names, values):
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
                raise ValueError(f"{name} must be a finite number.")
        if min_service < 0:
            raise ValueError("min_service must be non-negative minutes.")
        if max_service <= 0:
            raise ValueError("max_service must be greater than 0 minutes.")
        if not (min_service <= mode_service <= max_service):
            raise ValueError(
                "Service times must satisfy min_service <= mode_service <= max_service."
            )
        if seed is not None and (isinstance(seed, bool) or not isinstance(seed, int)):
            raise ValueError("seed must be an integer or None.")

        self.min_service = float(min_service)
        self.mode_service = float(mode_service)
        self.max_service = float(max_service)
        self._rng = random.Random(seed)

    def sample(self) -> float:
        """Draw one independent service time in minutes."""
        if self.min_service == self.max_service:
            return self.min_service
        # Python's random.triangular signature is (low, high, mode).
        return self._rng.triangular(self.min_service, self.max_service, self.mode_service)

    def sample_many(self, n: int) -> list[float]:
        """Generate n independent service times from this model's random stream."""
        if isinstance(n, bool) or not isinstance(n, int) or n < 0:
            raise ValueError("n must be a non-negative integer.")
        return [self.sample() for _ in range(n)]

    @property
    def theoretical_mean(self) -> float:
        """Analytical mean of a triangular distribution: (a + b + c) / 3."""
        return (self.min_service + self.mode_service + self.max_service) / 3.0

    @property
    def theoretical_variance(self) -> float:
        """Analytical variance: (a² + b² + c² - ab - ac - bc) / 18."""
        a, b, c = self.min_service, self.max_service, self.mode_service
        return (a * a + b * b + c * c - a * b - a * c - b * c) / 18.0
