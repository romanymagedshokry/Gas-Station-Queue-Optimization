"""Unit tests for FCFS Queue Manager and Pump Manager (S5)."""

import math
import pytest

from simulation.pump_manager import PumpManager
from simulation.queue_manager import FCFSQueueManager, QueuedCar


def test_fcfs_queue_ordering_and_time_weighted_average() -> None:
    qm = FCFSQueueManager()
    qm.enqueue(QueuedCar(car_id=1, arrival_time=2.0, service_time=3.0), current_time=2.0)
    qm.enqueue(QueuedCar(car_id=2, arrival_time=4.0, service_time=2.0), current_time=4.0)
    first = qm.dequeue(current_time=7.0)
    assert first is not None and first.car_id == 1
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
    per_pump = pm.per_pump_utilization(sim_duration=10.0)
    assert math.isclose(per_pump[0], 0.5, rel_tol=1e-9)
    assert math.isclose(per_pump[1], 0.8, rel_tol=1e-9)
    assert math.isclose(pm.overall_utilization(10.0), 0.65, rel_tol=1e-9)

    with pytest.raises(ValueError):
        pm.release_pump(pump_id=3, end_time=7.0)


def test_queue_area_is_clipped_at_observation_horizon_during_drain() -> None:
    qm = FCFSQueueManager(observation_horizon=5.0)
    qm.enqueue(QueuedCar(car_id=1, arrival_time=2.0, service_time=4.0), current_time=2.0)
    qm.finalize(5.0)
    qm.dequeue(current_time=9.0)
    assert math.isclose(qm.average_queue_length(5.0), 0.6, rel_tol=1e-9)
    assert qm.timeline[-1] == (5.0, 1)


def test_one_pump_serves_three_waiting_cars_in_fcfs_order() -> None:
    queue = FCFSQueueManager()
    pumps = PumpManager(num_pumps=1)

    first_pump = pumps.allocate_pump(car_id=1, start_time=0.0)
    assert first_pump is not None and first_pump.pump_id == 1

    for car_id, arrival_time in ((2, 1.0), (3, 2.0), (4, 3.0)):
        assert pumps.allocate_pump(car_id=car_id, start_time=arrival_time) is None
        queue.enqueue(
            QueuedCar(car_id=car_id, arrival_time=arrival_time, service_time=2.0),
            current_time=arrival_time,
        )

    served_order = [pumps.release_pump(1, 5.0)]
    while not queue.is_empty():
        next_car = queue.dequeue(current_time=5.0 + len(served_order) * 2.0)
        assert next_car is not None
        served_order.append(next_car.car_id)
        assigned = pumps.allocate_pump(
            car_id=next_car.car_id,
            start_time=5.0 + (len(served_order) - 1) * 2.0,
        )
        assert assigned is not None and assigned.pump_id == 1
        assert pumps.release_pump(
            1, 7.0 + (len(served_order) - 1) * 2.0
        ) == next_car.car_id

    assert served_order == [1, 2, 3, 4]
    assert queue.is_empty()
    assert pumps.busy_count() == 0


def test_simultaneous_arrivals_keep_insertion_order() -> None:
    queue = FCFSQueueManager()
    for car_id in (7, 8, 9):
        queue.enqueue(
            QueuedCar(car_id=car_id, arrival_time=4.0, service_time=1.5),
            current_time=4.0,
        )

    assert [queue.dequeue(4.0).car_id for _ in range(3)] == [7, 8, 9]
    assert queue.dequeue(4.0) is None


@pytest.mark.parametrize("num_pumps", range(1, 9))
def test_pump_manager_never_allocates_more_than_configured_pumps(num_pumps: int) -> None:
    manager = PumpManager(num_pumps=num_pumps)
    allocated = [
        manager.allocate_pump(car_id=car_id, start_time=0.0)
        for car_id in range(1, num_pumps + 2)
    ]

    assert sum(pump is not None for pump in allocated) == num_pumps
    assert manager.busy_count() == num_pumps
    assert allocated[-1] is None
    assert len({pump.pump_id for pump in allocated if pump is not None}) == num_pumps


def test_empty_queue_does_not_release_or_assign_another_car() -> None:
    queue = FCFSQueueManager()
    manager = PumpManager(num_pumps=1)
    assert queue.dequeue(current_time=0.0) is None

    manager.allocate_pump(car_id=1, start_time=0.0)
    assert manager.release_pump(pump_id=1, end_time=3.0) == 1
    assert queue.dequeue(current_time=3.0) is None
    assert manager.busy_count() == 0
