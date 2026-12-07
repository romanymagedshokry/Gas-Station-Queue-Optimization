import math
import pytest

from simulation.event_calendar import EventCalendar, EventType


def test_event_calendar_orders_by_time_then_event_priority():
    calendar = EventCalendar()
    calendar.schedule(5.0, EventType.ARRIVAL, car_id=2)
    calendar.schedule(5.0, EventType.SERVICE_END, car_id=1, pump_id=1, service_time=3.0)
    calendar.schedule(4.0, EventType.ARRIVAL, car_id=3)

    first = calendar.pop_next()
    second = calendar.pop_next()
    third = calendar.pop_next()

    assert first is not None and first.car_id == 3
    assert second is not None and second.event_type == EventType.SERVICE_END
    assert third is not None and third.event_type == EventType.ARRIVAL
    assert calendar.is_empty()


def test_event_calendar_rejects_invalid_event_times():
    calendar = EventCalendar()
    with pytest.raises(ValueError):
        calendar.schedule(float("nan"), EventType.ARRIVAL, car_id=1)
    with pytest.raises(ValueError):
        calendar.schedule(-1.0, EventType.ARRIVAL, car_id=1)
    with pytest.raises(ValueError):
        calendar.schedule(1.0, EventType.SERVICE_END, car_id=1, pump_id=1, service_time=math.inf)
