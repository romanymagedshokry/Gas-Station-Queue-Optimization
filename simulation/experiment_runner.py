"""Scenario & Replication Manager (S6): Runs scenarios 1..8 across N replications."""

from __future__ import annotations

import csv
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from simulation.config import SimulationConfig
from simulation.metrics import ScenarioSummary, aggregate_scenario_metrics
from simulation.results_analysis import RecommendationResult, recommend_optimal_pumps
from simulation.simulation_engine import GasStationSimulator, ReplicationResult


@dataclass
class ExperimentReport:
    """Complete output of comparing pump configurations 1..8 over multiple replications."""

    config: SimulationConfig
    scenarios: list[ScenarioSummary]
    recommendation: RecommendationResult
    replication_details: dict[int, list[ReplicationResult]]

    def to_dict(self, include_replications: bool = True) -> dict[str, Any]:
        """Serialize full report to a JSON-compatible dictionary."""
        recommended = self.recommendation.recommended_pumps
        default_detail_pump = (
            recommended if recommended is not None else self.scenarios[-1].num_pumps
        )
        rep0_traces: dict[int, dict[str, Any]] = {}
        for pump_count, reps in self.replication_details.items():
            if reps:
                first = reps[0]
                rep0_traces[pump_count] = {
                    "sample_event_log": [
                        {
                            "time": e.time,
                            "event_type": e.event_type,
                            "car_id": e.car_id,
                            "pump_id": e.pump_id,
                            "queue_length": e.queue_length,
                            "busy_pumps": e.busy_pumps,
                            "waiting_time": e.waiting_time,
                        }
                        for e in first.event_log[:120]
                    ],
                    "queue_timeline": [
                        {"time": round(t, 4), "queue_length": q}
                        for t, q in first.queue_timeline
                    ],
                    "waiting_times": [round(w, 4) for w in first.waiting_times],
                }

        payload: dict[str, Any] = {
            "config": self.config.to_dict(),
            "recommendation": self.recommendation.to_dict(),
            "scenarios": [s.to_dict() for s in self.scenarios],
            "default_detail_pump": default_detail_pump,
            "traces": rep0_traces,
        }
        if include_replications:
            payload["replications"] = {
                str(pump_count): [r.to_summary_dict() for r in reps]
                for pump_count, reps in self.replication_details.items()
            }
        return payload

    def save_to_disk(self, results_dir: str | Path) -> tuple[Path, Path]:
        """Export scenario_results.csv and comparison_summary.json to ``results_dir``."""
        out_dir = Path(results_dir)
        out_dir.mkdir(parents=True, exist_ok=True)

        csv_path = out_dir / "scenario_results.csv"
        fieldnames = [
            "num_pumps",
            "replications",
            "avg_waiting_time",
            "std_waiting_time",
            "standard_error_waiting_time",
            "ci95_waiting_time",
            "waiting_time_ci95_lower",
            "waiting_time_ci95_upper",
            "max_waiting_time_mean",
            "avg_service_time_mean",
            "avg_time_in_system_mean",
            "throughput_cars_per_hour_mean",
            "total_idle_time_mean",
            "pump_utilization",
            "pump_utilization_pct",
            "std_pump_utilization",
            "per_pump_utilization",
            "per_pump_utilization_pct",
            "avg_queue_length",
            "std_queue_length",
            "max_queue_length",
            "max_queue_length_peak",
            "cars_arrived_mean",
            "cars_served",
            "std_cars_served",
            "cars_completed_total_mean",
            "cars_served_during_drain_mean",
            "cars_waiting_at_horizon_mean",
            "cars_in_service_at_horizon_mean",
            "cars_remaining_at_horizon_mean",
            "drain_duration_mean",
            "meets_wait_target",
        ]
        with csv_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for s in self.scenarios:
                row = s.to_dict()
                # Keep per-pump values machine-readable inside their CSV cells.
                row["per_pump_utilization"] = json.dumps(row["per_pump_utilization"])
                row["per_pump_utilization_pct"] = json.dumps(row["per_pump_utilization_pct"])
                writer.writerow({k: row[k] for k in fieldnames})

        json_path = out_dir / "comparison_summary.json"
        with json_path.open("w", encoding="utf-8") as f:
            json.dump(self.to_dict(include_replications=True), f, indent=2, ensure_ascii=False)

        return csv_path, json_path


class ExperimentRunner:
    """Executes multi-replication experiments across pump scenarios 1..8."""

    def __init__(self, config: SimulationConfig) -> None:
        self.config = config

    def run_all_scenarios(self, capture_first_rep_trace: bool = True) -> ExperimentReport:
        """Simulate every pump count from min_pumps to max_pumps."""
        scenarios: list[ScenarioSummary] = []
        replication_details: dict[int, list[ReplicationResult]] = {}

        for num_pumps in range(self.config.min_pumps, self.config.max_pumps + 1):
            simulator = GasStationSimulator(self.config, num_pumps=num_pumps)
            reps: list[ReplicationResult] = []
            for rep_idx in range(self.config.num_replications):
                rep_result = simulator.run_replication(
                    replication_index=rep_idx,
                    seed=self.config.base_seed + rep_idx,
                    capture_trace=(capture_first_rep_trace and rep_idx == 0),
                )
                reps.append(rep_result)
            replication_details[num_pumps] = reps
            scenarios.append(
                aggregate_scenario_metrics(
                    reps, wait_threshold=self.config.wait_threshold
                )
            )

        recommendation = recommend_optimal_pumps(
            scenarios, wait_threshold=self.config.wait_threshold
        )
        return ExperimentReport(
            config=self.config,
            scenarios=scenarios,
            recommendation=recommendation,
            replication_details=replication_details,
        )


def run_full_experiment(
    arrival_rate: float = 0.85,
    min_service: float = 2.0,
    mode_service: float = 3.5,
    max_service: float = 6.0,
    sim_duration: float = 480.0,
    num_replications: int = 30,
    base_seed: int = 42,
    min_pumps: int = 1,
    max_pumps: int = 8,
    wait_threshold: float = 2.0,
) -> ExperimentReport:
    """Convenience function to validate inputs and run all pump scenarios."""
    cfg = SimulationConfig(
        arrival_rate=arrival_rate,
        min_service=min_service,
        mode_service=mode_service,
        max_service=max_service,
        sim_duration=sim_duration,
        num_replications=num_replications,
        base_seed=base_seed,
        min_pumps=min_pumps,
        max_pumps=max_pumps,
        wait_threshold=wait_threshold,
    )
    return ExperimentRunner(cfg).run_all_scenarios()
