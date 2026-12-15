"""Acceptance tests for S6 scenario execution, replication isolation, and exports."""

import csv
import json

from simulation.config import SimulationConfig
from simulation.experiment_runner import ExperimentRunner, run_full_experiment


def test_runs_each_pump_count_with_exact_replication_count():
    report = run_full_experiment(
        sim_duration=60,
        num_replications=3,
        base_seed=123,
        min_pumps=1,
        max_pumps=8,
    )

    assert list(report.replication_details) == list(range(1, 9))
    for pump_count, replications in report.replication_details.items():
        assert len(replications) == 3
        assert all(result.num_pumps == pump_count for result in replications)
        assert [result.replication_index for result in replications] == [0, 1, 2]
        assert [result.seed for result in replications] == [123, 124, 125]


def test_same_seed_reproduces_results_and_different_replications_use_different_seeds():
    first = run_full_experiment(
        sim_duration=60, num_replications=3, base_seed=77
    ).to_dict()
    second = run_full_experiment(
        sim_duration=60, num_replications=3, base_seed=77
    ).to_dict()

    assert first["replications"] == second["replications"]
    assert [row["seed"] for row in first["replications"]["1"]] == [77, 78, 79]


def test_common_random_numbers_keep_inputs_aligned_between_scenarios():
    report = run_full_experiment(
        sim_duration=60, num_replications=2, base_seed=19
    )

    for replication_index in range(2):
        one_pump = report.replication_details[1][replication_index]
        eight_pumps = report.replication_details[8][replication_index]
        assert one_pump.seed == eight_pumps.seed
        assert one_pump.cars_arrived == eight_pumps.cars_arrived


def test_saved_json_contains_individual_replication_records_and_csv_has_scenario_rows(tmp_path):
    config = SimulationConfig(
        sim_duration=60,
        num_replications=2,
        base_seed=5,
        min_pumps=1,
        max_pumps=2,
    )
    report = ExperimentRunner(config).run_all_scenarios()
    csv_path, json_path = report.save_to_disk(tmp_path)

    with csv_path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert [int(row["num_pumps"]) for row in rows] == [1, 2]

    payload = json.loads(json_path.read_text(encoding="utf-8"))
    assert set(payload["replications"]) == {"1", "2"}
    for pump_count in ("1", "2"):
        records = payload["replications"][pump_count]
        assert len(records) == 2
        assert all(record["num_pumps"] == int(pump_count) for record in records)
        assert [record["replication_index"] for record in records] == [0, 1]
        assert all("avg_waiting_time" in record for record in records)
