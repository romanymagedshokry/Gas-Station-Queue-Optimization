"""FCFS queue with time-weighted statistics over a defined observation horizon."""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
import math


@dataclass(frozen=True)
class QueuedCar:
    car_id: int
    arrival_time: float
    service_time: float


class FCFSQueueManager:
    """Maintains an FCFS queue and integrates queue length only in the observation window."""

    def __init__(self, observation_horizon: float | None = None) -> None:
        if observation_horizon is not None and (
            not math.isfinite(observation_horizon) or observation_horizon <= 0
        ):
            raise ValueError("observation_horizon must be finite and positive.")
        self._queue: deque[QueuedCar] = deque()
        self.observation_horizon = observation_horizon
        self._last_update_time = 0.0
        self._area_under_queue = 0.0
        self.max_queue_length = 0
        self.total_enqueued = 0
        self.timeline: list[tuple[float, int]] = [(0.0, 0)]

    def _accumulate_area(self, current_time: float) -> None:
        effective_time = (
            min(current_time, self.observation_horizon)
            if self.observation_horizon is not None
            else current_time
        )
        if effective_time < self._last_update_time:
            raise ValueError("Simulation clock moved backwards.")
        elapsed = effective_time - self._last_update_time
        if elapsed > 0:
            self._area_under_queue += len(self._queue) * elapsed
            self._last_update_time = effective_time

    def _record_timeline(self, current_time: float) -> None:
        if self.observation_horizon is not None and current_time > self.observation_horizon:
            return
        q_len = len(self._queue)
        if self.timeline and self.timeline[-1][0] == current_time:
            self.timeline[-1] = (current_time, q_len)
        else:
            self.timeline.append((current_time, q_len))

    def enqueue(self, car: QueuedCar, current_time: float) -> None:
        self._accumulate_area(current_time)
        self._queue.append(car)
        self.total_enqueued += 1
        if self.observation_horizon is None or current_time <= self.observation_horizon:
            self.max_queue_length = max(self.max_queue_length, len(self._queue))
        self._record_timeline(current_time)

    def dequeue(self, current_time: float) -> QueuedCar | None:
        if not self._queue:
            return None
        self._accumulate_area(current_time)
        car = self._queue.popleft()
        self._record_timeline(current_time)
        return car

    def finalize(self, sim_duration: float) -> None:
        """Close the queue-length integral at the observation horizon."""
        if sim_duration < self._last_update_time:
            raise ValueError("Observation horizon precedes the last queue update.")
        if self.observation_horizon is None:
            self.observation_horizon = sim_duration
        self._accumulate_area(sim_duration)
        self._record_timeline(sim_duration)

    def average_queue_length(self, sim_duration: float) -> float:
        if sim_duration <= 0:
            return 0.0
        self._accumulate_area(sim_duration)
        return self._area_under_queue / sim_duration

    @property
    def current_length(self) -> int:
        return len(self._queue)

    def is_empty(self) -> bool:
        return not self._queue

    def __len__(self) -> int:
        return len(self._queue)
