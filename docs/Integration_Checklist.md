# Integration Checklist — S1

Use this checklist during team integration. A checkbox should be marked complete only after the evidence has been reviewed. Do not invent member deadlines or claim an unverified handoff.

## 1. Shared project contract
- [x] Repository exists and is organized into application, API, simulation, tests, docs, and results.
- [x] Shared time unit is minutes.
- [x] Arrival rate is defined in cars/minute.
- [x] Baseline parameters and validation constraints are documented.
- [x] API endpoints and JSON request example are documented.
- [x] Recommendation rule is based on the upper 95% confidence bound, not a predetermined pump count.
- [ ] Confirm all team members have reviewed and accepted the shared contract.

## 2. Component handoff and integration
| Role | Expected component | Repository evidence | Integration review |
|---|---|---|---|
| S2 | Event calendar and DES engine | `simulation/event_calendar.py`, `simulation/simulation_engine.py` | [ ] Owner walkthrough [ ] Interface checked [ ] Tests passed |
| S3 | Poisson arrivals / Exponential inter-arrivals | `simulation/arrival_model.py` | [ ] Owner walkthrough [ ] Interface checked [ ] Tests passed |
| S4 | Triangular service-time model | `simulation/service_model.py` | [ ] Owner walkthrough [ ] Interface checked [ ] Tests passed |
| S5 | FCFS queue and pump allocation | `simulation/queue_manager.py`, `simulation/pump_manager.py` | [ ] Owner walkthrough [ ] Interface checked [ ] Tests passed |
| S6 | Scenarios and replications | `simulation/experiment_runner.py` | [ ] Owner walkthrough [ ] Interface checked [ ] Tests passed |
| S7 | Metrics and statistical analysis | `simulation/metrics.py`, `simulation/results_analysis.py` | [ ] Owner walkthrough [ ] Interface checked [ ] Tests passed |
| S8 | Flask API | `app/app.py`, `app/routes.py`, `api/index.py` | [ ] Owner walkthrough [ ] JSON contract checked [ ] API tests passed |
| S9 | Frontend | `app/templates/`, `app/static/`, `public/` | [ ] Owner walkthrough [ ] API keys checked [ ] Browser test passed |
| S10 | Documentation and testing | `docs/`, `tests/`, `README.md` | [ ] Owner walkthrough [ ] Docs checked [ ] Test report checked |

## 3. End-to-end acceptance
- [ ] Install dependencies from `requirements.txt` in a clean environment.
- [ ] Run the complete test suite with `python -m pytest -v`.
- [ ] Start the application using `python -m app`.
- [ ] Confirm `GET /api/health` returns a successful JSON response.
- [ ] Confirm `GET /api/defaults` returns the agreed defaults and units.
- [ ] Submit a valid `POST /api/simulate` request and inspect all pump scenarios.
- [ ] Submit an invalid request and confirm HTTP 400 with an `error` field.
- [ ] Export CSV and confirm it matches the scenario results.
- [ ] Check that frontend labels and values match backend response keys.
- [ ] Verify that the recommendation follows the upper 95% confidence-bound rule.
- [ ] Capture screenshots or logs for the final demonstration.

## 4. Presentation readiness
- [ ] Explain the problem and objective.
- [ ] Explain Poisson arrivals and Exponential inter-arrival times.
- [ ] Explain Triangular service-time parameters.
- [ ] Explain FCFS, pumps, event calendar, and the drain policy.
- [ ] Show the experiment settings and replication method.
- [ ] Show actual results for 1–8 pumps and the confidence-bound decision.
- [ ] State model limitations and that outputs are simulated, not field measurements.
- [ ] Each member can explain their own code and integration point.

## 5. Team coordination log
| Role / owner | Assigned deliverable | Agreed due date | Received date | Commit / PR | Status / evidence |
|---|---|---|---|---|---|
| S1 | Coordination, integration, presentation | To be agreed by team | — | — | In progress |
| S2 | Simulation engine | To be agreed by team | — | — | Files present; owner sign-off pending |
| S3 | Arrival model | To be agreed by team | — | — | File present; owner sign-off pending |
| S4 | Service-time model | To be agreed by team | — | — | Files present; owner sign-off pending |
| S5 | Queue and pump manager | To be agreed by team | — | — | Files present; owner sign-off pending |
| S6 | Experiment runner | To be agreed by team | — | — | File present; owner sign-off pending |
| S7 | Metrics and analysis | To be agreed by team | — | — | Files present; owner sign-off pending |
| S8 | Flask API | To be agreed by team | — | — | Files present; owner sign-off pending |
| S9 | Frontend | To be agreed by team | — | — | Files present; owner sign-off pending |
| S10 | Documentation and tests | To be agreed by team | — | — | Files present; owner sign-off pending |

## 6. Handoff evidence format
For every component, record:
- GitHub commit or pull-request URL.
- File paths delivered.
- Screenshot, test output, or reproducible run command.
- Input/output interface and dependencies.
- Known limitations or unresolved issues.
- Owner's confirmation that they can explain the implementation.

**Status note:** Repository file presence is not proof of an individual handoff, deadline completion, or member understanding. Those items require team confirmation.
