# Project Requirements & Shared Interface Contract

## 1. Purpose and scope
The Gas Station Queue Optimization Simulator models vehicles arriving at a station, waiting in one shared queue, receiving service from homogeneous pumps, and departing. It compares pump configurations from 1 through 8 and identifies the smallest configuration that satisfies the waiting-time target using repeated simulation experiments.

The application consists of a Python discrete-event simulation, a Flask JSON API, and a browser interface.

## 2. Agreed units and baseline assumptions
- All durations, timestamps, waiting times, and service times are measured in **minutes**.
- `arrival_rate` is measured in **cars per minute**, not cars per hour.
- Baseline arrival rate: 0.85 cars/minute (51 cars/hour).
- Arrivals follow a homogeneous Poisson process; inter-arrival times are Exponential with rate `arrival_rate`.
- Service durations follow Triangular(`min_service`, `mode_service`, `max_service`).
- Baseline service parameters: 2.0, 3.5, and 6.0 minutes; theoretical mean service time is 3.8333 minutes.
- One infinite-capacity FCFS queue feeds homogeneous pumps.
- Baseline observation horizon: 480 minutes; arrivals stop at the horizon and already accepted customers are served during the drain phase.
- Baseline replications: 30; base random seed: 42.
- Pump comparison range: 1–8.
- Baseline waiting-time target: 2.0 minutes.

## 3. Input contract
| Key | Type | Unit | Default | Meaning |
|---|---|---|---:|---|
| `arrival_rate` | number | cars/minute | 0.85 | Poisson arrival rate |
| `min_service` | number | minutes | 2.0 | Minimum triangular service time |
| `mode_service` | number | minutes | 3.5 | Most likely triangular service time |
| `max_service` | number | minutes | 6.0 | Maximum triangular service time |
| `sim_duration` | number | minutes | 480.0 | Observation horizon |
| `num_replications` | integer | count | 30 | Independent replications |
| `base_seed` | integer | integer | 42 | Reproducibility seed |
| `wait_threshold` | number | minutes | 2.0 | Maximum acceptable average wait |
| `selected_pumps` | integer or null | pumps | null | Optional dashboard focus; null means automatic |

The simulation configuration also contains `min_pumps=1` and `max_pumps=8`. The API validates user inputs and enforces workload limits. The service parameters must satisfy min ≤ mode ≤ max; numeric inputs must be finite; counts must be integers.

## 4. Shared API contract
All JSON requests use `Content-Type: application/json`.

### Endpoints
- `GET /api/health`: process health response.
- `GET /api/defaults`: validated default configuration, including units and theoretical means.
- `POST /api/simulate`: executes all pump scenarios and returns configuration, scenario results, recommendation, and detail/replication data.
- `POST /api/export/csv`: accepts the same scenario configuration and returns scenario-level CSV.

### Example request
```json
{
  "arrival_rate": 0.85,
  "min_service": 2.0,
  "mode_service": 3.5,
  "max_service": 6.0,
  "sim_duration": 480.0,
  "num_replications": 30,
  "base_seed": 42,
  "wait_threshold": 2.0,
  "selected_pumps": null
}
```

### Error contract
Invalid content type, malformed JSON, non-object request bodies, invalid values, or requests exceeding API workload limits return HTTP 400 with a JSON `error` field. Unexpected simulation failures return HTTP 500 with a generic JSON error; technical details remain in server logs.

## 5. Output / metric contract
Scenario outputs include, where applicable:
- `num_pumps`, `replications`
- `avg_waiting_time`, `std_waiting_time`, `standard_error_waiting_time`
- `ci95_waiting_time`, `waiting_time_ci95_lower`, `waiting_time_ci95_upper`
- `pump_utilization_pct`, `avg_queue_length`, `max_queue_length`
- `cars_arrived_mean`, `cars_served`, horizon/drain counts
- `meets_wait_target`

The recommendation is the **smallest pump count whose upper 95% confidence bound for mean waiting time is ≤ wait_threshold**. Do not hard-code a preferred pump count.

## 6. Component ownership (S1–S10)
| Role | Responsibility | Main files / outputs |
|---|---|---|
| S1 | Team Leader & Project Management | Repository, scope, integration, checklist, presentation |
| S2 | Simulation Engine & Discrete-Event Logic | `simulation/simulation_engine.py`, `event_calendar.py` |
| S3 | Arrival Process | `simulation/arrival_model.py` |
| S4 | Service-Time Model | `simulation/service_model.py` |
| S5 | FCFS Queue & Pump Allocation | `simulation/queue_manager.py`, `pump_manager.py` |
| S6 | Scenario & Replication Manager | `simulation/experiment_runner.py` |
| S7 | Performance Metrics & Analysis | `simulation/metrics.py`, `results_analysis.py` |
| S8 | Flask Backend & API | `app/app.py`, `app/routes.py`, `api/index.py` |
| S9 | Frontend Development | `app/templates/`, `app/static/` |
| S10 | Documentation, Testing & User Guide | `docs/`, `tests/`, `README.md` |

Role labels identify workstreams; they are not personal names.

## 7. Integration rules
1. Keep all time values in minutes and arrival rate in cars/minute.
2. Preserve agreed function signatures and JSON keys; coordinate changes before merging.
3. Each component owner supplies their files, a run/test result, and a short explanation.
4. Integrate components without silently changing another member's simulation logic.
5. Run unit, integration, API, and frontend checks after merging.
6. Store experiment configuration alongside reported results.
7. Present measured results and the statistical decision rule, not an assumed pump count.

## 8. Baseline result (reference, not a hard-coded rule)
The documented baseline run used 30 replications and selected 5 pumps: mean wait 0.3883 minutes and upper 95% confidence bound 0.4427 minutes. Four pumps had an upper bound of 2.2497 minutes and did not satisfy the conservative 2-minute criterion. These are simulation results under the stated assumptions, not real station measurements.

## 9. Repository map
- `simulation/`: stochastic models, event engine, queues, experiments, and metrics.
- `app/` and `api/`: Flask routes and browser application.
- `public/`: deployment-facing static assets.
- `tests/`: automated tests.
- `results/`: generated CSV and JSON results.
- `sample_service_time/`: sample service-time data and generator.
- `docs/`: project, model, API, testing, and user documentation.
