# Gas Station Queue Optimization Simulator

A Flask-based web application powered by a **Discrete-Event Simulation (DES)** engine. It models Poisson vehicle arrivals, exponential inter-arrival times, triangular fueling service times, a shared FCFS queue, and multiple pumps. The dashboard compares pump scenarios from 1 to 8 and supports capacity-planning decisions.

> **Live Demo:** [Open the Gas Station Queue Optimization Simulator](https://gas-station-queue-optimization-flas.vercel.app/) (availability is subject to the external hosting service).

## Features

- Configurable Poisson arrivals and triangular service times
- FCFS shared queue and multi-pump resource allocation
- Discrete-event future event calendar
- Multiple replications and Common Random Numbers across pump scenarios
- Correct observation-horizon and drain-period accounting
- Full waiting-time cohort, including customers still waiting at the observation horizon
- Observation-window pump utilization, queue length, throughput, and idle time
- 95% Student-t confidence intervals and conservative SLA recommendation
- Flask JSON API, CSV export, and JSON report export
- Existing bilingual Arabic/English interface, RTL/LTR, dark/light themes, and responsive layout

## Scientific accounting

New arrivals stop at the configured observation horizon. Customers already accepted continue through a separate drain period until all have completed. Average waiting time includes their full waits. Pump utilization and time-weighted queue length are measured only during the configured observation horizon. The recommendation is the smallest pump count whose upper 95% confidence bound for mean waiting time satisfies the SLA. See `docs/STATISTICAL_METHODOLOGY.md`.

## Project structure

```text
app/                 Flask application, routes, templates, static assets
api/                 Vercel WSGI entry point
simulation/           DES models, engine, metrics, experiment runner
tests/                Unit and integration tests
results/              Regenerated CSV and JSON experiment outputs
docs/                 Audit, methodology, results, API, testing, deployment guides
public/                Static asset mirror retained for hosting compatibility
vercel.json            Vercel routing configuration
requirements.txt       Python dependencies
```

## Local setup (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m app
```

Open `http://127.0.0.1:5000/`. Health check: `http://127.0.0.1:5000/api/health`.

## Tests

```powershell
python -m pytest -v
node --check app/static/js/script.js
```

Flask must be installed from `requirements.txt` for the Flask integration tests.

## Final baseline result

For the default configuration (0.85 cars/minute, Triangular(2, 3.5, 6) minutes, 480-minute observation, 30 replications, seed 42, 2-minute SLA), the corrected engine recommends **5 pumps**. The 5-pump mean wait is 0.3883 minutes and its upper 95% confidence bound is 0.4427 minutes. Four pumps have an upper bound of 2.2497 minutes and do not satisfy the conservative criterion. Full data: `results/scenario_results.csv` and `results/comparison_summary.json`.

## Deployment

A Vercel Python entry point and route configuration are included. A live deployment has not been verified from this workspace; see `docs/DEPLOYMENT_GUIDE.md` for deployment and smoke-test steps.
