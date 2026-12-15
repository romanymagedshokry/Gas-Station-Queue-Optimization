"""Unit tests for the Triangular service-time model (S4)."""

import math
import pytest

from simulation.service_model import (
    ServiceTimeModel,
    generate_service_time,
    sample_service_time,
)


def test_service_model_validation() -> None:
    with pytest.raises(ValueError):
        ServiceTimeModel(-0.1, 2.0, 4.0)
    with pytest.raises(ValueError):
        ServiceTimeModel(3.0, 2.0, 5.0)
    with pytest.raises(ValueError):
        ServiceTimeModel(1.0, 6.0, 5.0)
    with pytest.raises(ValueError):
        ServiceTimeModel(1.0, float("nan"), 5.0)
    with pytest.raises(ValueError):
        ServiceTimeModel(1.0, 2.0, float("inf"))
    with pytest.raises(ValueError):
        ServiceTimeModel(0.0, 0.0, 0.0)
    with pytest.raises(ValueError):
        ServiceTimeModel(1.0, 2.0, 4.0, seed=1.5)


def test_service_samples_within_bounds_and_match_mean() -> None:
    model = ServiceTimeModel(min_service=2.0, mode_service=3.5, max_service=6.5, seed=99)
    samples = model.sample_many(5000)
    assert all(2.0 <= x <= 6.5 for x in samples)
    empirical_mean = sum(samples) / len(samples)
    assert math.isclose(empirical_mean, model.theoretical_mean, rel_tol=0.03)


def test_zero_minimum_is_allowed_when_service_duration_can_be_positive() -> None:
    model = ServiceTimeModel(0.0, 1.0, 3.0, seed=7)
    samples = model.sample_many(100)
    assert all(0.0 <= value <= 3.0 for value in samples)


def test_degenerate_triangular_returns_constant() -> None:
    val = generate_service_time(3.0, 3.0, 3.0, seed=1)
    assert val == 3.0


def test_sample_service_time_seed_is_reproducible() -> None:
    first = sample_service_time(2.0, 3.5, 6.0, seed=42)
    second = sample_service_time(2.0, 3.5, 6.0, seed=42)
    assert first == second
    assert 2.0 <= first <= 6.0


def test_sample_many_rejects_invalid_count() -> None:
    model = ServiceTimeModel(2.0, 3.5, 6.0, seed=42)
    with pytest.raises(ValueError):
        model.sample_many(-1)
    with pytest.raises(ValueError):
        model.sample_many(1.5)
