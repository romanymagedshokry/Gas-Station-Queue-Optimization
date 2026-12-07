"""Unit tests for FCFS Queue Manager and Pump Manager (S5)."""

import math
import pytest

from simulation.pump_manager import PumpManager
from simulation.queue_manager import FCFSQueueManager, QueuedCar


def test_fcfs_queue_ordering_and_time_weighted_average() -> None:
    qm = FCFSQueueManager()
    # Queue empty from t=0 to t=2 -> area=0
    qm.enqueue(QueuedCar(car_id=1, arrival_time=2.0, service_time=3.0), current_time=2.0)
    # Length 1 from t=2 to t=4 -> area=2
    qm.enqueue(QueuedCar(car_id=2, arrival_time=4.0, service_time=2.0), current_time=4.0)
    # Length 2 from t=4 to t=7 -> area=6 (total=8)
    first = qm.dequeue(current_time=7.0)
    assert first is not None and first.car_id == 1
    # Length 1 from t=7 to t=10 -> area=3 (total=11)
    second = qm.dequeue(current_time=10.0)
    assert second is not None and second.car_id == 2
    qm.finalize(sim_duration=10.0)

    assert qm.max_queue_length == 2
    assert math.isclose(qm.average_queue_length(10.0), 1.1, rel_tol=1e-9)


def test_pump_allocation_and_utilization() -> None:
    pm = PumpManager(num_pumps=2)
    p1 = pm.allocate_pump(car_id=10, start_time=1.0)
    p2 = pm.allocate_pump(car_id=11, start_time=2.0)
    assert p1 is not None and p1.pump_id == 1
    assert p2 is not None and p2.pump_id == 2
    assert pm.allocate_pump(car_id=12, start_time=3.0) is None

    assert pm.release_pump(pump_id=1, end_time=6.0) == 10
    # Pump 1 busy for 5 min out of 10 -> 0.5
    # Pump 2 still busy from t=2 to horizon t=10 -> 8 min out of 10 -> 0.8
    per_pump = pm.per_pump_utilization(sim_duration=10.0)
    assert math.isclose(per_pump[0], 0.5, rel_tol=1e-9)
    assert math.isclose(per_pump[1], 0.8, rel_tol=1e-9)
    assert math.isclose(pm.overall_utilization(10.0), 0.65, rel_tol=1e-9)

    with pytest.raises(ValueError):
        pm.release_pump(pump_id=3, end_time=7.0)


def test_queue_area_is_clipped_at_observation_horizon_during_drain() -> None:
    qm = FCFSQueueManager(observation_horizon=5.0)
    qm.enqueue(QueuedCar(car_id=1, arrival_time=2.0, service_time=4.0), current_time=2.0)
    # Freeze observation metrics before the customer is removed during drain.
    qm.finalize(5.0)
    qm.dequeue(current_time=9.0)
    assert math.isclose(qm.average_queue_length(5.0), 0.6, rel_tol=1e-9)
    assert qm.timeline[-1] == (5.0, 1)
