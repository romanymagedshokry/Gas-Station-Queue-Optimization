"""Simulation configuration and validation (all time units in minutes)."""

from __future__ import annotations

import math
from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class SimulationConfig:
    """Validated inputs for a Poisson-arrival, triangular-service queue model."""

    arrival_rate: float = 0.85
    min_service: float = 2.0
    mode_service: float = 3.5
    max_service: float = 6.0
    sim_duration: float = 480.0
    num_replications: int = 30
    base_seed: int = 42
    min_pumps: int = 1
    max_pumps: int = 8
    wait_threshold: float = 2.0

    def __post_init__(self) -> None:
        self.validate()

    def validate(self) -> None:
        """Reject non-finite, non-positive, or inconsistent parameters."""
        numeric = {
            "arrival_rate": self.arrival_rate,
            "min_service": self.min_service,
            "mode_service": self.mode_service,
            "max_service": self.max_service,
            "sim_duration": self.sim_duration,
            "wait_threshold": self.wait_threshold,
        }
        for name, value in numeric.items():
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
                raise ValueError(f"{name} must be a finite number.")

        integer_values = {
            "num_replications": self.num_replications,
            "base_seed": self.base_seed,
            "min_pumps": self.min_pumps,
            "max_pumps": self.max_pumps,
        }
        for name, value in integer_values.items():
            if isinstance(value, bool) or not isinstance(value, int):
                raise ValueError(f"{name} must be an integer.")

        if self.arrival_rate <= 0:
            raise ValueError("arrival_rate must be greater than 0 cars/minute.")
        if self.min_service < 0:
            raise ValueError("min_service must be non-negative minutes.")
        if self.max_service <= 0:
            raise ValueError("max_service must be greater than 0 minutes.")
        if not (self.min_service <= self.mode_service <= self.max_service):
            raise ValueError("Service time parameters must satisfy min_service <= mode_service <= max_service.")
        if self.sim_duration <= 0:
            raise ValueError("sim_duration must be greater than 0 minutes.")
        if not 1 <= self.num_replications <= 500:
            raise ValueError("num_replications must be between 1 and 500.")
        if not (1 <= self.min_pumps <= self.max_pumps <= 16):
            raise ValueError("Pump range must satisfy 1 <= min_pumps <= max_pumps <= 16.")
        if self.wait_threshold <= 0:
            raise ValueError("wait_threshold must be greater than 0 minutes.")

    @property
    def theoretical_mean_service(self) -> float:
        return (self.min_service + self.mode_service + self.max_service) / 3.0

    @property
    def theoretical_mean_interarrival(self) -> float:
        return 1.0 / self.arrival_rate

    @property
    def traffic_intensity_single_pump(self) -> float:
        return self.arrival_rate * self.theoretical_mean_service

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["time_unit"] = "minutes"
        data["cars_per_hour"] = round(self.arrival_rate * 60.0, 2)
        data["theoretical_mean_service"] = round(self.theoretical_mean_service, 4)
        data["theoretical_mean_interarrival"] = round(self.theoretical_mean_interarrival, 4)
        return data
