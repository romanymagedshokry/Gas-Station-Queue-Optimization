"""Service-Time Model (S4): Triangular distribution for fueling duration in minutes."""

from __future__ import annotations

import random
import math


def generate_service_time(
    min_service: float,
    mode_service: float,
    max_service: float,
    seed: int | None = None,
) -> float:
    """Sample a single fueling service duration from Triangular(min, mode, max)."""
    model = ServiceTimeModel(min_service, mode_service, max_service, seed=seed)
    return model.sample()


class ServiceTimeModel:
    """Independent fueling duration generator using a Triangular distribution."""

    def __init__(
        self,
        min_service: float,
        mode_service: float,
        max_service: float,
        seed: int | None = None,
    ) -> None:
        values = (min_service, mode_service, max_service)
        if any(not math.isfinite(value) for value in values):
            raise ValueError("Service time parameters must be finite numbers.")
        if min_service <= 0:
            raise ValueError("min_service must be greater than 0 minutes.")
        if not (min_service <= mode_service <= max_service):
            raise ValueError(
                "Service times must satisfy min_service <= mode_service <= max_service."
            )
        self.min_service = float(min_service)
        self.mode_service = float(mode_service)
        self.max_service = float(max_service)
        self._rng = random.Random(seed)

    def sample(self) -> float:
        """Draw an independent service time (minutes)."""
        if self.min_service == self.max_service:
            return self.min_service
        # Python's random.triangular signature is (low, high, mode).
        return self._rng.triangular(self.min_service, self.max_service, self.mode_service)

    def sample_many(self, n: int) -> list[float]:
        """Generate ``n`` independent service times."""
        if n < 0:
            raise ValueError("n must be non-negative.")
        return [self.sample() for _ in range(n)]

    @property
    def theoretical_mean(self) -> float:
        """Analytical mean (a + b + c) / 3."""
        return (self.min_service + self.mode_service + self.max_service) / 3.0

    @property
    def theoretical_variance(self) -> float:
        """Analytical variance (a^2 + b^2 + c^2 - ab - ac - bc) / 18."""
        a, b, c = self.min_service, self.max_service, self.mode_service
        return (a * a + b * b + c * c - a * b - a * c - b * c) / 18.0
