# User Guide

## 1. Requirements

- Python 3.x
- pip
- A modern web browser
- Git (only needed to clone the repository)

## 2. Install and run locally

Clone the repository and enter its folder:

```bash
git clone https://github.com/romanymagedshokry/Gas-Station-Queue-Optimization.git
cd Gas-Station-Queue-Optimization
```

Create and activate a virtual environment.

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal, then activate again.

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies and start the Flask app:

```bash
python -m pip install -r requirements.txt
python -m app
```

Open **http://127.0.0.1:5000/** in a browser. The health endpoint is **http://127.0.0.1:5000/api/health**. Stop the server with Ctrl+C.

## 3. Configure a scenario

The form accepts the following values (all time values are in minutes):

| Input | Meaning | Default |
|---|---|---:|
| Arrival rate | Mean arrivals per minute (Poisson rate, lambda) | 0.85 |
| Minimum service | Minimum triangular service duration | 2.0 |
| Most likely service | Mode of the triangular service distribution | 3.5 |
| Maximum service | Maximum triangular service duration | 6.0 |
| Simulation duration | Observation-window length | 480 |
| Replications | Number of repeated runs per pump scenario | 30 |
| Waiting-time target | Maximum acceptable mean waiting time | 2.0 |
| Random seed | Base seed for reproducibility | 42 |

The service values must satisfy `min_service <= mode_service <= max_service`. The arrival rate, duration, and waiting-time target must be positive. The engine compares pump counts from 1 through 8 in the web application.

## 4. Run and inspect the results

1. Enter the scenario parameters, or choose one of the available presets.
2. Select **Auto** to inspect the default/recommended scenario, or select a pump count to inspect that scenario.
3. Run the simulation. The page compares the pump scenarios from 1 to 8.
4. Review the recommendation banner and comparison table.
5. Inspect average waiting time and its confidence interval, pump utilization, average/maximum queue length, and cars served.
6. Use the charts to compare waiting time against the target and to inspect utilization/queue trade-offs.
7. Open the replication and event tabs for run-level details and the sample event trace.
8. Export the scenario comparison as CSV or the displayed report as JSON.
9. Use the language and theme controls if needed.

## 5. Understand the reported measures

- **Average waiting time:** Mean time from arrival until service begins for the accepted customer cohort. Customers still waiting at the observation horizon are included after the simulation drains the system.
- **Pump utilization:** Occupied pump time divided by the configured observation-window time. Drain time is not added to the observation window.
- **Average queue length:** Time-weighted average number of customers waiting during the observation window.
- **Maximum queue length:** Peak queue size during the observation window.
- **Cars served:** Customers completing service by the observation horizon. The report also distinguishes customers completing during the drain phase.
- **Recommendation:** The smallest tested pump count whose upper 95% confidence bound for mean waiting time meets the configured target. If no tested count qualifies, the report indicates that the target was not met.

A confidence interval describes uncertainty in the estimated scenario mean; it does not guarantee the waiting time of every individual customer. Simulation results are conditional on the selected assumptions and are not measurements from a live gas station.

## 6. Troubleshooting

- **Module not found:** Confirm the virtual environment is active and run `python -m pip install -r requirements.txt`.
- **PowerShell activation blocked:** Use the process-scoped execution-policy command shown above; it affects only the current PowerShell process.
- **Invalid service values:** Ensure minimum ≤ most likely ≤ maximum.
- **API returns HTTP 400:** Check the JSON/input types and parameter bounds; the API also limits the workload to protect the service.
- **Port already in use:** Stop the other process using port 5000 or adjust the Flask run configuration in `app/__main__.py`.
