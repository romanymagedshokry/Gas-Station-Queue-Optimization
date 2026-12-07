"""Event Calendar (S2): Priority-queue future event list for Discrete-Event Simulation."""

from __future__ import annotations

import heapq
import math
from dataclasses import dataclass, field
from enum import IntEnum


class EventType(IntEnum):
    """Core discrete events ordered by tie-breaking priority at equal timestamps.

    Processing SERVICE_END and DEPARTURE before ARRIVAL at identical timestamps ensures
    a freeing pump can immediately accept a waiting/arriving vehicle without artificial delay.
    """

    SERVICE_END = 1
    DEPARTURE = 2
    ARRIVAL = 3
    SERVICE_START = 4


@dataclass(order=True)
class SimEvent:
    """Single scheduled event on the simulation clock."""

    time: float
    priority: int
    seq_id: int
    event_type: EventType = field(compare=False)
    car_id: int = field(compare=False)
    pump_id: int | None = field(default=None, compare=False)
    service_time: float | None = field(default=None, compare=False)


class EventCalendar:
    """Min-heap Future Event List (FEL) ordered chronologically."""

    def __init__(self) -> None:
        self._heap: list[SimEvent] = []
        self._next_seq: int = 0

    def schedule(
        self,
        time: float,
        event_type: EventType,
        car_id: int,
        pump_id: int | None = None,
        service_time: float | None = None,
    ) -> SimEvent:
        """Schedule a new event at ``time`` minutes."""
        if isinstance(time, bool) or not isinstance(time, (int, float)) or not math.isfinite(time) or time < 0:
            raise ValueError("Event time must be a finite non-negative number.")
        if service_time is not None and (
            isinstance(service_time, bool)
            or not isinstance(service_time, (int, float))
            or not math.isfinite(service_time)
            or service_time <= 0
        ):
            raise ValueError("service_time must be a finite positive number when provided.")
        self._next_seq += 1
        event = SimEvent(
            time=float(time),
            priority=int(event_type),
            seq_id=self._next_seq,
            event_type=event_type,
            car_id=car_id,
            pump_id=pump_id,
            service_time=service_time,
        )
        heapq.heappush(self._heap, event)
        return event

    def pop_next(self) -> SimEvent | None:
        """Pop and return the earliest scheduled event, or None if empty."""
        if not self._heap:
            return None
        return heapq.heappop(self._heap)

    def peek_time(self) -> float | None:
        """Inspect the timestamp of the next scheduled event without popping."""
        return self._heap[0].time if self._heap else None

    def is_empty(self) -> bool:
        """Return True when no pending events remain."""
        return len(self._heap) == 0

    def __len__(self) -> int:
        return len(self._heap)
