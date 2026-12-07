# Team Responsibilities

This document records the ten responsibility areas (S1–S10) in the team's execution plan. The labels are role identifiers from the plan; they are not personal names.

| Member label | Responsibility | Main project area / expected output |
|---|---|---|
| S1 | Team Leader & Project Management | Project scope, GitHub repository, integration checklist, presentation, coordination |
| S2 | Simulation Engine & Discrete-Event Logic | `simulation/simulation_engine.py`, `simulation/event_calendar.py`; event lifecycle and engine integration |
| S3 | Arrival Process | `simulation/arrival_model.py`; Poisson arrivals and exponential inter-arrival times |
| S4 | Service-Time Model | `simulation/service_model.py`; triangular service-time sampling and validation |
| S5 | FCFS Queue & Pump Allocation | `simulation/queue_manager.py`, `simulation/pump_manager.py`; waiting line and pump assignment |
| S6 | Scenario & Replication Manager | `simulation/experiment_runner.py`; scenarios from 1–8 pumps and reproducible replications |
| S7 | Performance Metrics & Analysis | `simulation/metrics.py`, `simulation/results_analysis.py`; metrics, comparison, and recommendation |
| S8 | Flask Backend & API | `app/app.py`, `app/routes.py`, `api/index.py`; Flask application and JSON endpoints |
| S9 | Frontend — HTML/CSS/JavaScript | `app/templates/`, `app/static/`; parameter input, dashboard, charts, and API integration |
| S10 | Documentation, Testing & User Guide | `README.md`, `docs/`, `tests/`; methodology, validation, user guidance, and test records |

## Individual evidence expected by the team plan

Each member should be prepared to provide:

- The code or project artifact for their assigned responsibility.
- A screenshot or run result demonstrating that their part works.
- A short explanation of inputs, processing logic, and outputs.
- Five likely discussion questions with answers.
- A small practical demonstration showing understanding of the implementation.

## Integration rules

- Keep time units in minutes.
- Agree on function interfaces and JSON field names before changing them.
- Preserve consistency between the Python engine and browser results.
- Compare all pump scenarios from 1 to 8 before accepting a recommendation.
- Record the configuration and replication count for every reported result.
- Each member should understand how their component connects to the complete system.
