"""Performance Metrics Aggregation (S7): Mean, std, and CI across replications."""

from __future__ import annotations

import math
from dataclasses import asdict, dataclass
from typing import Any, Sequence

from simulation.simulation_engine import ReplicationResult


def _mean_std_ci(values: Sequence[float]) -> tuple[float, float, float]:
    """Return (mean, sample_std, 95%_ci_half_width) for a sequence of observations."""
    n = len(values)
    if n == 0:
        return 0.0, 0.0, 0.0
    mean = sum(values) / n
    if n == 1:
        return mean, 0.0, 0.0
    variance = sum((x - mean) ** 2 for x in values) / (n - 1)
    std = math.sqrt(variance)
    # Exact tabulated two-sided 95% Student-t critical values for df <= 30.
    # For larger df use a high-accuracy Cornish-Fisher expansion.
    df = n - 1
    t_table = {
        1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571,
        6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228,
        11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131,
        16: 2.120, 17: 2.110, 18: 2.101, 19: 2.093, 20: 2.086,
        21: 2.080, 22: 2.074, 23: 2.069, 24: 2.064, 25: 2.060,
        26: 2.056, 27: 2.052, 28: 2.048, 29: 2.045, 30: 2.042,
    }
    if df in t_table:
        t_critical = t_table[df]
    else:
        z = 1.959963984540054
        z3, z5, z7 = z ** 3, z ** 5, z ** 7
        t_critical = (
            z
            + (z3 + z) / (4 * df)
            + (5 * z5 + 16 * z3 + 3 * z) / (96 * df ** 2)
            + (3 * z7 + 19 * z5 + 17 * z3 - 15 * z) / (384 * df ** 3)
        )
    ci_half = t_critical * (std / math.sqrt(n))
    return mean, std, ci_half


@dataclass(frozen=True)
class ScenarioSummary:
    """Aggregated performance metrics across all replications for one pump count."""

    num_pumps: int
    replications: int
    avg_waiting_time: float
    std_waiting_time: float
    standard_error_waiting_time: float
    ci95_waiting_time: float
    waiting_time_ci95_lower: float
    waiting_time_ci95_upper: float
    max_waiting_time_mean: float
    avg_service_time_mean: float
    avg_time_in_system_mean: float
    throughput_cars_per_hour_mean: float
    total_idle_time_mean: float
    pump_utilization: float
    std_pump_utilization: float
    per_pump_utilization: list[float]
    avg_queue_length: float
    std_queue_length: float
    max_queue_length: float
    max_queue_length_peak: int
    cars_arrived_mean: float
    cars_served: float
    std_cars_served: float
    cars_completed_total_mean: float
    cars_served_during_drain_mean: float
    cars_waiting_at_horizon_mean: float
    cars_in_service_at_horizon_mean: float
    cars_remaining_at_horizon_mean: float
    drain_duration_mean: float
    meets_wait_target: bool

    def to_dict(self) -> dict[str, Any]:
        """Serialize scenario metrics to JSON-compatible dictionary."""
        raw = asdict(self)
        return {
            "num_pumps": raw["num_pumps"],
            "replications": raw["replications"],
            "avg_waiting_time": round(raw["avg_waiting_time"], 4),
            "std_waiting_time": round(raw["std_waiting_time"], 4),
            "standard_error_waiting_time": round(raw["standard_error_waiting_time"], 4),
            "ci95_waiting_time": round(raw["ci95_waiting_time"], 4),
            "waiting_time_ci95_lower": round(raw["waiting_time_ci95_lower"], 4),
            "waiting_time_ci95_upper": round(raw["waiting_time_ci95_upper"], 4),
            "max_waiting_time_mean": round(raw["max_waiting_time_mean"], 4),
            "avg_service_time_mean": round(raw["avg_service_time_mean"], 4),
            "avg_time_in_system_mean": round(raw["avg_time_in_system_mean"], 4),
            "throughput_cars_per_hour_mean": round(raw["throughput_cars_per_hour_mean"], 4),
            "total_idle_time_mean": round(raw["total_idle_time_mean"], 4),
            "pump_utilization": round(raw["pump_utilization"], 4),
            "pump_utilization_pct": round(raw["pump_utilization"] * 100.0, 2),
            "std_pump_utilization": round(raw["std_pump_utilization"], 4),
            "per_pump_utilization": [round(u, 4) for u in raw["per_pump_utilization"]],
            "per_pump_utilization_pct": [
                round(u * 100.0, 2) for u in raw["per_pump_utilization"]
            ],
            "avg_queue_length": round(raw["avg_queue_length"], 4),
            "std_queue_length": round(raw["std_queue_length"], 4),
            "max_queue_length": round(raw["max_queue_length"], 2),
            "max_queue_length_peak": raw["max_queue_length_peak"],
            "cars_arrived_mean": round(raw["cars_arrived_mean"], 2),
            "cars_served": round(raw["cars_served"], 2),
            "std_cars_served": round(raw["std_cars_served"], 2),
            "cars_completed_total_mean": round(raw["cars_completed_total_mean"], 2),
            "cars_served_during_drain_mean": round(raw["cars_served_during_drain_mean"], 2),
            "cars_waiting_at_horizon_mean": round(raw["cars_waiting_at_horizon_mean"], 2),
            "cars_in_service_at_horizon_mean": round(raw["cars_in_service_at_horizon_mean"], 2),
            "cars_remaining_at_horizon_mean": round(raw["cars_remaining_at_horizon_mean"], 2),
            "drain_duration_mean": round(raw["drain_duration_mean"], 4),
            "meets_wait_target": raw["meets_wait_target"],
        }


def aggregate_scenario_metrics(
    replications: Sequence[ReplicationResult],
    wait_threshold: float = 2.0,
) -> ScenarioSummary:
    """Aggregate replication results into mean/std/CI metrics for one pump count."""
    if not replications:
        raise ValueError("At least one ReplicationResult is required.")

    num_pumps = replications[0].num_pumps
    n_reps = len(replications)

    wait_mean, wait_std, wait_ci = _mean_std_ci([r.avg_waiting_time for r in replications])
    max_wait_mean, _, _ = _mean_std_ci([r.max_waiting_time for r in replications])
    avg_service_mean, _, _ = _mean_std_ci([r.avg_service_time for r in replications])
    avg_system_mean, _, _ = _mean_std_ci([r.avg_time_in_system for r in replications])
    throughput_mean, _, _ = _mean_std_ci([r.throughput_cars_per_hour for r in replications])
    idle_time_mean, _, _ = _mean_std_ci([r.total_idle_time for r in replications])
    util_mean, util_std, _ = _mean_std_ci([r.pump_utilization for r in replications])
    q_mean, q_std, _ = _mean_std_ci([r.avg_queue_length for r in replications])
    max_q_mean, _, _ = _mean_std_ci([float(r.max_queue_length) for r in replications])
    arrived_mean, _, _ = _mean_std_ci([float(r.cars_arrived) for r in replications])
    served_mean, served_std, _ = _mean_std_ci([float(r.cars_served) for r in replications])
    completed_total_mean, _, _ = _mean_std_ci([float(r.cars_completed_total) for r in replications])
    drain_served_mean, _, _ = _mean_std_ci([float(r.cars_served_during_drain) for r in replications])
    waiting_horizon_mean, _, _ = _mean_std_ci([float(r.cars_waiting_at_horizon) for r in replications])
    in_service_horizon_mean, _, _ = _mean_std_ci([float(r.cars_in_service_at_horizon) for r in replications])
    remaining_horizon_mean, _, _ = _mean_std_ci([float(r.cars_remaining_at_horizon) for r in replications])
    drain_duration_mean, _, _ = _mean_std_ci([float(r.drain_duration) for r in replications])

    per_pump_means: list[float] = []
    for p_idx in range(num_pumps):
        p_vals = [r.per_pump_utilization[p_idx] for r in replications]
        per_pump_means.append(sum(p_vals) / n_reps)

    return ScenarioSummary(
        num_pumps=num_pumps,
        replications=n_reps,
        avg_waiting_time=wait_mean,
        std_waiting_time=wait_std,
        standard_error_waiting_time=wait_std / math.sqrt(n_reps),
        ci95_waiting_time=wait_ci,
        waiting_time_ci95_lower=max(0.0, wait_mean - wait_ci),
        waiting_time_ci95_upper=wait_mean + wait_ci,
        max_waiting_time_mean=max_wait_mean,
        avg_service_time_mean=avg_service_mean,
        avg_time_in_system_mean=avg_system_mean,
        throughput_cars_per_hour_mean=throughput_mean,
        total_idle_time_mean=idle_time_mean,
        pump_utilization=util_mean,
        std_pump_utilization=util_std,
        per_pump_utilization=per_pump_means,
        avg_queue_length=q_mean,
        std_queue_length=q_std,
        max_queue_length=max_q_mean,
        max_queue_length_peak=max(r.max_queue_length for r in replications),
        cars_arrived_mean=arrived_mean,
        cars_served=served_mean,
        std_cars_served=served_std,
        cars_completed_total_mean=completed_total_mean,
        cars_served_during_drain_mean=drain_served_mean,
        cars_waiting_at_horizon_mean=waiting_horizon_mean,
        cars_in_service_at_horizon_mean=in_service_horizon_mean,
        cars_remaining_at_horizon_mean=remaining_horizon_mean,
        drain_duration_mean=drain_duration_mean,
        # Conservative SLA rule: the upper 95% confidence bound must meet the target.
        meets_wait_target=(wait_mean + wait_ci) <= wait_threshold,
    )
