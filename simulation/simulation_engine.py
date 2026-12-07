"""Discrete-Event Simulation Engine (S2): Core clock, FEL loop, and single-run output."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from simulation.arrival_model import ArrivalModel
from simulation.config import SimulationConfig
from simulation.event_calendar import EventCalendar, EventType
from simulation.pump_manager import PumpManager
from simulation.queue_manager import FCFSQueueManager, QueuedCar
from simulation.service_model import ServiceTimeModel


@dataclass(frozen=True)
class EventLogEntry:
    """Human-readable trace record for one discrete event."""

    time: float
    event_type: str
    car_id: int
    pump_id: int | None
    queue_length: int
    busy_pumps: int
    waiting_time: float | None = None


@dataclass
class ReplicationResult:
    """One replication; customer outcomes include the drain, time metrics do not."""

    num_pumps: int
    replication_index: int
    seed: int
    sim_duration: float
    cars_arrived: int
    cars_started_service: int
    cars_served: int
    cars_in_queue_at_end: int
    avg_waiting_time: float
    max_waiting_time: float
    avg_service_time: float
    avg_time_in_system: float
    throughput_cars_per_hour: float
    total_idle_time: float
    pump_utilization: float
    per_pump_utilization: list[float]
    per_pump_cars_served: list[int]
    avg_queue_length: float
    max_queue_length: int
    cars_started_service_by_horizon: int
    cars_served_by_horizon: int
    cars_started_service_total: int
    cars_completed_total: int
    cars_served_during_drain: int
    cars_waiting_at_horizon: int
    cars_in_service_at_horizon: int
    cars_remaining_at_horizon: int
    drain_duration: float
    waiting_times: list[float] = field(default_factory=list)
    queue_timeline: list[tuple[float, int]] = field(default_factory=list)
    event_log: list[EventLogEntry] = field(default_factory=list)

    def to_summary_dict(self) -> dict[str, Any]:
        return {
            "num_pumps": self.num_pumps,
            "replication_index": self.replication_index,
            "seed": self.seed,
            "sim_duration": round(self.sim_duration, 4),
            "cars_arrived": self.cars_arrived,
            "cars_started_service": self.cars_started_service,
            "cars_served": self.cars_served,
            "cars_in_queue_at_end": self.cars_in_queue_at_end,
            "avg_waiting_time": round(self.avg_waiting_time, 4),
            "max_waiting_time": round(self.max_waiting_time, 4),
            "avg_service_time": round(self.avg_service_time, 4),
            "avg_time_in_system": round(self.avg_time_in_system, 4),
            "throughput_cars_per_hour": round(self.throughput_cars_per_hour, 4),
            "total_idle_time": round(self.total_idle_time, 4),
            "pump_utilization": round(self.pump_utilization, 4),
            "per_pump_utilization": [round(u, 4) for u in self.per_pump_utilization],
            "per_pump_cars_served": self.per_pump_cars_served,
            "avg_queue_length": round(self.avg_queue_length, 4),
            "max_queue_length": self.max_queue_length,
            "cars_started_service_by_horizon": self.cars_started_service_by_horizon,
            "cars_served_by_horizon": self.cars_served_by_horizon,
            "cars_started_service_total": self.cars_started_service_total,
            "cars_completed_total": self.cars_completed_total,
            "cars_served_during_drain": self.cars_served_during_drain,
            "cars_waiting_at_horizon": self.cars_waiting_at_horizon,
            "cars_in_service_at_horizon": self.cars_in_service_at_horizon,
            "cars_remaining_at_horizon": self.cars_remaining_at_horizon,
            "drain_duration": round(self.drain_duration, 4),
        }


class GasStationSimulator:
    """Runs one discrete-event simulation replication for a fixed pump count."""

    def __init__(self, config: SimulationConfig, num_pumps: int) -> None:
        if isinstance(num_pumps, bool) or not isinstance(num_pumps, int) or num_pumps < 1:
            raise ValueError("num_pumps must be a positive integer.")
        self.config = config
        self.num_pumps = int(num_pumps)

    def run_replication(
        self,
        replication_index: int = 0,
        seed: int | None = None,
        capture_trace: bool = False,
        max_log_entries: int = 250,
    ) -> ReplicationResult:
        """Run arrivals up to the observation horizon, then drain the system."""
        rep_seed = self.config.base_seed + replication_index if seed is None else int(seed)
        arrival_model = ArrivalModel(self.config.arrival_rate, seed=rep_seed * 10007 + 1)
        service_model = ServiceTimeModel(
            self.config.min_service,
            self.config.mode_service,
            self.config.max_service,
            seed=rep_seed * 10007 + 2,
        )
        horizon = self.config.sim_duration
        calendar = EventCalendar()
        queue_mgr = FCFSQueueManager(observation_horizon=horizon)
        pump_mgr = PumpManager(self.num_pumps)

        # Pre-generating both streams gives every pump scenario identical arrivals
        # and customer service requirements (Common Random Numbers).
        arrivals = arrival_model.generate_arrivals(horizon)
        service_times = {a.car_id: service_model.sample() for a in arrivals}
        arrival_lookup = {a.car_id: a.arrival_time for a in arrivals}
        for arrival in arrivals:
            calendar.schedule(arrival.arrival_time, EventType.ARRIVAL, arrival.car_id)

        waiting_times: list[float] = []
        started_service_times: list[float] = []
        cars_served = 0
        cars_served_by_horizon = 0
        cars_started_by_horizon = 0
        last_event_time = horizon
        event_log: list[EventLogEntry] = []

        def record_event(time: float, label: str, car_id: int, pump_id: int | None = None,
                         wait: float | None = None) -> None:
            if capture_trace and len(event_log) < max_log_entries:
                event_log.append(EventLogEntry(
                    time=round(time, 4), event_type=label, car_id=car_id,
                    pump_id=pump_id, queue_length=queue_mgr.current_length,
                    busy_pumps=pump_mgr.busy_count(),
                    waiting_time=round(wait, 4) if wait is not None else None,
                ))

        def process_event(event: Any) -> None:
            nonlocal cars_served, last_event_time
            clock = event.time
            last_event_time = max(last_event_time, clock)
            if event.event_type == EventType.ARRIVAL:
                car_id = event.car_id
                service_duration = service_times[car_id]
                record_event(clock, "Arrival", car_id)
                allocated = pump_mgr.allocate_pump(car_id, clock)
                if allocated is not None:
                    wait = clock - arrival_lookup[car_id]
                    waiting_times.append(wait)
                    started_service_times.append(service_duration)
                    record_event(clock, "Service Start", car_id, allocated.pump_id, wait)
                    calendar.schedule(clock + service_duration, EventType.SERVICE_END,
                                      car_id, allocated.pump_id, service_duration)
                else:
                    queue_mgr.enqueue(QueuedCar(car_id, arrival_lookup[car_id], service_duration), clock)
            elif event.event_type == EventType.SERVICE_END:
                assert event.pump_id is not None
                finished_car_id = pump_mgr.release_pump(event.pump_id, clock)
                cars_served += 1
                record_event(clock, "Service End", finished_car_id, event.pump_id)
                record_event(clock, "Departure", finished_car_id, event.pump_id)
                next_car = queue_mgr.dequeue(clock)
                if next_car is not None:
                    wait = clock - next_car.arrival_time
                    waiting_times.append(wait)
                    started_service_times.append(next_car.service_time)
                    allocated = pump_mgr.allocate_pump(next_car.car_id, clock)
                    assert allocated is not None
                    record_event(clock, "Service Start", next_car.car_id, allocated.pump_id, wait)
                    calendar.schedule(clock + next_car.service_time, EventType.SERVICE_END,
                                      next_car.car_id, allocated.pump_id, next_car.service_time)

        # Observation phase: process every event at or before the horizon.
        while not calendar.is_empty() and (calendar.peek_time() or 0.0) <= horizon:
            event = calendar.pop_next()
            if event is None:
                break
            process_event(event)
            if event.event_type == EventType.SERVICE_END:
                cars_served_by_horizon += 1

        cars_started_by_horizon = len(waiting_times)
        cars_waiting_at_horizon = queue_mgr.current_length
        cars_in_service_at_horizon = pump_mgr.busy_count()
        utilization_at_horizon = pump_mgr.per_pump_utilization(horizon)
        avg_queue_at_horizon = queue_mgr.average_queue_length(horizon)
        peak_queue_at_horizon = queue_mgr.max_queue_length
        per_pump_served_at_horizon = [pump.cars_served for pump in pump_mgr.pumps]
        queue_mgr.finalize(horizon)

        # Drain phase: no more arrivals are scheduled; complete all accepted cars.
        while not calendar.is_empty():
            event = calendar.pop_next()
            if event is None:
                break
            process_event(event)

        avg_wait = sum(waiting_times) / len(waiting_times) if waiting_times else 0.0
        max_wait = max(waiting_times) if waiting_times else 0.0
        avg_service = sum(started_service_times) / len(started_service_times) if started_service_times else 0.0
        time_in_system = [w + service for w, service in zip(waiting_times, started_service_times)]
        avg_time_in_system = sum(time_in_system) / len(time_in_system) if time_in_system else 0.0
        cars_served_during_drain = cars_served - cars_served_by_horizon
        drain_duration = max(0.0, last_event_time - horizon)

        return ReplicationResult(
            num_pumps=self.num_pumps,
            replication_index=replication_index,
            seed=rep_seed,
            sim_duration=horizon,
            cars_arrived=len(arrivals),
            cars_started_service=cars_started_by_horizon,
            cars_served=cars_served_by_horizon,
            cars_in_queue_at_end=cars_waiting_at_horizon,
            avg_waiting_time=avg_wait,
            max_waiting_time=max_wait,
            avg_service_time=avg_service,
            avg_time_in_system=avg_time_in_system,
            throughput_cars_per_hour=(cars_served_by_horizon / horizon) * 60.0,
            total_idle_time=sum((1.0 - u) * horizon for u in utilization_at_horizon),
            pump_utilization=sum(utilization_at_horizon) / len(utilization_at_horizon),
            per_pump_utilization=utilization_at_horizon,
            per_pump_cars_served=per_pump_served_at_horizon,
            avg_queue_length=avg_queue_at_horizon,
            max_queue_length=peak_queue_at_horizon,
            cars_started_service_by_horizon=cars_started_by_horizon,
            cars_served_by_horizon=cars_served_by_horizon,
            cars_started_service_total=len(waiting_times),
            cars_completed_total=cars_served,
            cars_served_during_drain=cars_served_during_drain,
            cars_waiting_at_horizon=cars_waiting_at_horizon,
            cars_in_service_at_horizon=cars_in_service_at_horizon,
            cars_remaining_at_horizon=cars_waiting_at_horizon + cars_in_service_at_horizon,
            drain_duration=drain_duration,
            waiting_times=waiting_times if capture_trace else [],
            queue_timeline=queue_mgr.timeline if capture_trace else [],
            event_log=event_log if capture_trace else [],
        )

