"""Unit tests for the Triangular service-time model (S4)."""

import math
import pytest

from simulation.service_model import ServiceTimeModel, generate_service_time


def test_service_model_validation() -> None:
    with pytest.raises(ValueError):
        ServiceTimeModel(0.0, 2.0, 4.0)
    with pytest.raises(ValueError):
        ServiceTimeModel(3.0, 2.0, 5.0)
    with pytest.raises(ValueError):
        ServiceTimeModel(1.0, 6.0, 5.0)
    with pytest.raises(ValueError):
        ServiceTimeModel(1.0, float("nan"), 5.0)


def test_service_samples_within_bounds_and_match_mean() -> None:
    model = ServiceTimeModel(min_service=2.0, mode_service=3.5, max_service=6.5, seed=99)
    samples = model.sample_many(5000)
    assert all(2.0 <= x <= 6.5 for x in samples)
    empirical_mean = sum(samples) / len(samples)
    assert math.isclose(empirical_mean, model.theoretical_mean, rel_tol=0.03)


def test_degenerate_triangular_returns_constant() -> None:
    val = generate_service_time(3.0, 3.0, 3.0, seed=1)
    assert val == 3.0
