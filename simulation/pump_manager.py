"""Pump Manager (S5): Manages fuel pump availability, allocation, and busy-time accounting."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Pump:
    """Represents a single fuel pump resource."""

    pump_id: int
    is_busy: bool = False
    current_car_id: int | None = None
    busy_since: float | None = None
    total_busy_time: float = 0.0
    cars_served: int = 0

    def start_service(self, car_id: int, start_time: float) -> None:
        if self.is_busy:
            raise RuntimeError(f"Pump {self.pump_id} is already busy.")
        self.is_busy = True
        self.current_car_id = car_id
        self.busy_since = float(start_time)

    def finish_service(self, end_time: float) -> int:
        if not self.is_busy or self.busy_since is None or self.current_car_id is None:
            raise RuntimeError(f"Pump {self.pump_id} is not currently serving a car.")
        if end_time < self.busy_since:
            raise ValueError("Service end time cannot precede service start time.")
        car_id = self.current_car_id
        self.total_busy_time += end_time - self.busy_since
        self.cars_served += 1
        self.is_busy = False
        self.current_car_id = None
        self.busy_since = None
        return car_id

    def busy_time_at_horizon(self, sim_duration: float) -> float:
        """Total busy time accumulated strictly within [0, sim_duration]."""
        extra = 0.0
        if self.is_busy and self.busy_since is not None and sim_duration > self.busy_since:
            extra = sim_duration - self.busy_since
        return min(sim_duration, self.total_busy_time + extra)


class PumpManager:
    """Manages ``num_pumps`` fuel pumps and allocates the lowest-index idle pump."""

    def __init__(self, num_pumps: int) -> None:
        if isinstance(num_pumps, bool) or not isinstance(num_pumps, int) or num_pumps < 1:
            raise ValueError("num_pumps must be a positive integer.")
        self.num_pumps = int(num_pumps)
        self.pumps: list[Pump] = [Pump(pump_id=i + 1) for i in range(self.num_pumps)]

    def get_available_pump(self) -> Pump | None:
        """Return the first idle pump, or None if all pumps are busy."""
        for pump in self.pumps:
            if not pump.is_busy:
                return pump
        return None

    def has_available_pump(self) -> bool:
        return self.get_available_pump() is not None

    def allocate_pump(self, car_id: int, start_time: float) -> Pump | None:
        """Assign an idle pump to ``car_id`` at ``start_time``."""
        pump = self.get_available_pump()
        if pump is None:
            return None
        pump.start_service(car_id=car_id, start_time=start_time)
        return pump

    def release_pump(self, pump_id: int, end_time: float) -> int:
        """Release ``pump_id`` at ``end_time`` and return the served car ID."""
        if pump_id < 1 or pump_id > self.num_pumps:
            raise ValueError(f"Invalid pump_id {pump_id}.")
        return self.pumps[pump_id - 1].finish_service(end_time=end_time)

    def busy_count(self) -> int:
        return sum(1 for pump in self.pumps if pump.is_busy)

    def per_pump_utilization(self, sim_duration: float) -> list[float]:
        """Return utilization fraction (0.0..1.0) for each pump over [0, sim_duration]."""
        if sim_duration <= 0:
            return [0.0 for _ in self.pumps]
        return [pump.busy_time_at_horizon(sim_duration) / sim_duration for pump in self.pumps]

    def overall_utilization(self, sim_duration: float) -> float:
        """Return average utilization fraction (0.0..1.0) across all pumps."""
        per_pump = self.per_pump_utilization(sim_duration)
        return sum(per_pump) / len(per_pump)
