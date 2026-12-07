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
