"""Integration tests for Discrete-Event Simulation Engine and Experiment Runner (S2/S6/S7)."""

import csv
import json

from simulation.config import SimulationConfig
from simulation.experiment_runner import run_full_experiment
from simulation.simulation_engine import GasStationSimulator


def test_more_pumps_reduce_waiting_time_and_utilization() -> None:
    cfg = SimulationConfig(
        arrival_rate=0.9,
        min_service=2.0,
        mode_service=3.5,
        max_service=6.0,
        sim_duration=480.0,
        num_replications=10,
        base_seed=42,
    )
    rep_1 = GasStationSimulator(cfg, num_pumps=1).run_replication(0, capture_trace=True)
    rep_4 = GasStationSimulator(cfg, num_pumps=4).run_replication(0, capture_trace=True)

    assert rep_1.cars_arrived == rep_4.cars_arrived  # CRN guarantees identical arrivals
    assert rep_4.avg_waiting_time < rep_1.avg_waiting_time
    assert rep_4.pump_utilization < rep_1.pump_utilization
    assert 0.0 <= rep_1.pump_utilization <= 1.0
    assert 0.0 <= rep_4.pump_utilization <= 1.0
    assert len(rep_4.event_log) > 0
    assert len(rep_4.queue_timeline) >= 2


def test_full_experiment_1_to_8_recommendation() -> None:
    report = run_full_experiment(
        arrival_rate=0.85,
        min_service=2.0,
        mode_service=3.5,
        max_service=6.0,
        sim_duration=480.0,
        num_replications=15,
        base_seed=42,
    )
    assert [s.num_pumps for s in report.scenarios] == list(range(1, 9))
    assert report.recommendation.target_met is True
    rec = report.recommendation.recommended_pumps
    assert rec is not None and 1 <= rec <= 8
    rec_scenario = next(s for s in report.scenarios if s.num_pumps == rec)
    assert rec_scenario.avg_waiting_time <= 2.0
    if rec > 1:
        prev_scenario = next(s for s in report.scenarios if s.num_pumps == rec - 1)
        assert prev_scenario.meets_wait_target is False
        assert prev_scenario.waiting_time_ci95_upper > 2.0


def test_determinism_across_runs() -> None:
    r1 = run_full_experiment(num_replications=5, base_seed=101).to_dict()
    r2 = run_full_experiment(num_replications=5, base_seed=101).to_dict()
    assert r1["scenarios"] == r2["scenarios"]
    assert r1["recommendation"] == r2["recommendation"]


def test_drain_period_includes_customers_waiting_at_observation_horizon() -> None:
    cfg = SimulationConfig(
        arrival_rate=1.2,
        min_service=4.0,
        mode_service=4.5,
        max_service=5.0,
        sim_duration=10.0,
        num_replications=1,
        base_seed=7,
    )
    result = GasStationSimulator(cfg, num_pumps=1).run_replication(0, capture_trace=True)
    assert result.cars_waiting_at_horizon > 0
    assert result.cars_completed_total == result.cars_arrived
    assert result.cars_started_service_total == result.cars_arrived
    assert result.cars_served == result.cars_served_by_horizon
    assert result.cars_served_during_drain > 0
    assert result.drain_duration > 0
    assert len(result.waiting_times) == result.cars_arrived
    assert result.avg_waiting_time == sum(result.waiting_times) / len(result.waiting_times)
    assert result.avg_queue_length >= 0
    assert result.pump_utilization <= 1.0
    assert result.cars_served_during_drain == result.cars_completed_total - result.cars_served_by_horizon
    assert result.cars_remaining_at_horizon == (
        result.cars_waiting_at_horizon + result.cars_in_service_at_horizon
    )
    assert result.throughput_cars_per_hour >= 0
    assert result.total_idle_time >= 0
    assert result.avg_time_in_system >= result.avg_waiting_time


def test_observation_utilization_is_not_inflated_by_drain_time() -> None:
    cfg = SimulationConfig(
        arrival_rate=0.8,
        min_service=5.0,
        mode_service=5.0,
        max_service=5.0,
        sim_duration=5.0,
        num_replications=1,
        base_seed=11,
    )
    result = GasStationSimulator(cfg, num_pumps=1).run_replication(0)
    assert result.drain_duration >= 0
    assert 0.0 <= result.pump_utilization <= 1.0


def test_scenario_csv_exports_per_pump_utilization(tmp_path) -> None:
    report = run_full_experiment(
        arrival_rate=0.85,
        min_service=2.0,
        mode_service=3.5,
        max_service=6.0,
        sim_duration=30.0,
        num_replications=2,
        base_seed=17,
    )
    csv_path, _ = report.save_to_disk(tmp_path)
    with csv_path.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))

    assert len(rows) == 8
    for row in rows:
        utilizations = json.loads(row["per_pump_utilization"])
        percentages = json.loads(row["per_pump_utilization_pct"])
        assert len(utilizations) == int(row["num_pumps"])
        assert len(percentages) == int(row["num_pumps"])
        assert all(0.0 <= value <= 1.0 for value in utilizations)
        assert all(0.0 <= value <= 100.0 for value in percentages)
