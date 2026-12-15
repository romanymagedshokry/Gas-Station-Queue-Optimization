# S6 — Scenario & Replication Manager

## Responsibility

S6 is implemented in `simulation/experiment_runner.py`. It orchestrates the S2 engine; it does not implement the event loop itself. For every configured pump count, it runs the requested number of independent replications and collects the returned metrics.

## Run an experiment

From the repository root:

```python
from simulation.experiment_runner import run_full_experiment

report = run_full_experiment(
    arrival_rate=0.85,
    min_service=2.0,
    mode_service=3.5,
    max_service=6.0,
    sim_duration=480.0,
    num_replications=30,  # change this to the required replication count
    base_seed=42,
    min_pumps=1,
    max_pumps=8,
    wait_threshold=2.0,
)

csv_path, json_path = report.save_to_disk("results")
print(csv_path, json_path)
```

Or construct a validated `SimulationConfig` and pass it to `ExperimentRunner(config)`.

## Scenario and replication logic

- The outer loop evaluates every integer pump count from `min_pumps` through `max_pumps` (1–8 by default).
- The inner loop runs replication indices from zero to `num_replications - 1`.
- Replication seed = `base_seed + replication_index`. Therefore replications use different seeds, and repeating the experiment with the same configuration and base seed reproduces the same results.
- The engine derives separate random streams for arrivals and service times from each replication seed. It also uses common random numbers across pump-count scenarios: a given replication index uses the same arrival and service requirements for every pump count. This makes scenario comparisons fairer.
- Every replication is stored under its pump-count key in `ExperimentReport.replication_details`. Each JSON replication record includes `num_pumps`, `replication_index`, `seed`, and its performance metrics.
- `results/scenario_results.csv` contains aggregated metrics for each pump-count scenario. `results/comparison_summary.json` contains both scenario summaries and the detailed replication records, as well as the trace sample for the first replication.

## Handoff to S7

S6 supplies raw replication outcomes and aggregated scenario metrics. S7's `recommend_optimal_pumps` function evaluates the waiting-time target using the upper 95% confidence bound. The recommendation is a downstream analysis result, not a decision made by the S2 simulation engine.

## Verification

Run the focused S6 tests:

```bash
pytest -q tests/test_experiment_runner.py
```

Run the complete project test suite:

```bash
pytest -q
```
