import math
import pytest

from simulation.config import SimulationConfig


def test_config_rejects_non_finite_values():
    for value in (math.nan, math.inf, -math.inf):
        with pytest.raises(ValueError):
            SimulationConfig(arrival_rate=value)
        with pytest.raises(ValueError):
            SimulationConfig(sim_duration=value)


def test_config_rejects_non_integer_replication_count():
    with pytest.raises(ValueError):
        SimulationConfig(num_replications=2.5)


def test_confidence_interval_uses_student_t_for_small_samples():
    from simulation.metrics import _mean_std_ci

    mean, std, half_width = _mean_std_ci([1.0, 3.0])
    assert mean == 2.0
    assert std == 2 ** 0.5
    assert half_width == pytest.approx(12.706 * std / (2 ** 0.5), rel=1e-6)


def test_config_accepts_zero_minimum_with_positive_maximum():
    config = SimulationConfig(min_service=0.0, mode_service=1.0, max_service=3.0)
    assert config.min_service == 0.0
    assert config.mode_service == 1.0
    assert config.max_service == 3.0
