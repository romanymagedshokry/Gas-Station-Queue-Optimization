"""Unit tests for the Poisson/Exponential arrival process (S3)."""

import math
import pytest

from simulation.arrival_model import ArrivalModel, generate_interarrival_times


def test_arrival_rate_validation() -> None:
    with pytest.raises(ValueError):
        ArrivalModel(arrival_rate=0)
    with pytest.raises(ValueError):
        ArrivalModel(arrival_rate=-0.5)
    with pytest.raises(ValueError):
        ArrivalModel(arrival_rate=0.5).generate_arrivals(0)
    with pytest.raises(ValueError):
        ArrivalModel(arrival_rate=float("inf"))


def test_arrivals_are_chronological_and_within_horizon() -> None:
    model = ArrivalModel(arrival_rate=0.8, seed=123)
    arrivals = model.generate_arrivals(sim_duration=240.0)
    assert len(arrivals) > 50
    times = [a.arrival_time for a in arrivals]
    assert times == sorted(times)
    assert all(0.0 < t < 240.0 for t in times)
    assert all(a.interarrival_time > 0.0 for a in arrivals)


def test_arrival_reproducibility_and_empirical_mean() -> None:
    g1 = generate_interarrival_times(arrival_rate=1.0, sim_duration=2000.0, seed=77)
    g2 = generate_interarrival_times(arrival_rate=1.0, sim_duration=2000.0, seed=77)
    assert g1 == g2
    empirical_mean = sum(g1) / len(g1)
    assert math.isclose(empirical_mean, 1.0, rel_tol=0.1)

def test_generate_arrival_times_returns_sorted_times_inside_horizon() -> None:
    from simulation.arrival_model import generate_arrival_times

    times = generate_arrival_times(rate=0.85, duration=480.0, seed=42)
    assert times
    assert times == sorted(times)
    assert all(0.0 < time < 480.0 for time in times)


def test_generate_arrival_times_is_reproducible() -> None:
    from simulation.arrival_model import generate_arrival_times

    first = generate_arrival_times(rate=0.85, duration=480.0, seed=123)
    second = generate_arrival_times(rate=0.85, duration=480.0, seed=123)
    assert first == second


def test_hourly_rate_is_converted_to_per_minute() -> None:
    from simulation.arrival_model import generate_arrival_times

    hourly = generate_arrival_times(rate=60.0, duration=2000.0, seed=7, rate_unit="cars_per_hour")
    per_minute = generate_arrival_times(rate=1.0, duration=2000.0, seed=7, rate_unit="cars_per_minute")
    assert hourly == per_minute


def test_higher_arrival_rate_reduces_mean_interarrival_time() -> None:
    from simulation.arrival_model import generate_arrival_times

    low_rate = generate_arrival_times(rate=0.5, duration=20000.0, seed=11)
    high_rate = generate_arrival_times(rate=1.0, duration=20000.0, seed=11)
    low_gaps = [b - a for a, b in zip([0.0] + low_rate[:-1], low_rate)]
    high_gaps = [b - a for a, b in zip([0.0] + high_rate[:-1], high_rate)]
    assert sum(high_gaps) / len(high_gaps) < sum(low_gaps) / len(low_gaps)


def test_generate_arrival_times_rejects_invalid_inputs() -> None:
    from simulation.arrival_model import generate_arrival_times

    with pytest.raises(ValueError):
        generate_arrival_times(rate=0, duration=10)
    with pytest.raises(ValueError):
        generate_arrival_times(rate=1, duration=0)
    with pytest.raises(ValueError):
        generate_arrival_times(rate=1, duration=10, rate_unit="cars_per_day")

