# Testing and Verification Report (S10)

## 1. Scope

This report maps the S10 acceptance areas to the tests present in the repository. A test being present in source code is not the same as a test having been executed successfully. Execution status is therefore stated separately.

## 2. Test inventory

The current repository source contains 39 test functions across seven modules (parameterized tests may produce more collected test cases):

| Module | Test functions | Main coverage |
|---|---:|---|
| `tests/test_arrival.py` | 8 | Positive/invalid rates, chronological arrivals, horizon boundary, reproducibility, hourly-rate conversion, rate/inter-arrival relationship |
| `tests/test_service.py` | 6 | Triangular parameter validation, sample bounds and mean, zero minimum, degenerate distribution, reproducibility, invalid sample count |
| `tests/test_queue.py` | 7 | FCFS order, simultaneous arrivals, queue time average, pump allocation/utilization, one-pump queue, pump limit, empty queue |
| `tests/test_config.py` | 4 | Non-finite values, integer validation, Student-t confidence interval, zero minimum |
| `tests/test_event_calendar.py` | 2 | Event ordering/priority and invalid event times |
| `tests/test_simulation.py` | 6 | 1–8 pump experiment, recommendation, determinism, drain-period accounting, utilization horizon, CSV output |
| `tests/test_flask_app.py` | 6 | Home/health, API-engine consistency, validation, malformed/non-JSON requests, non-finite/non-integer inputs, workload cap |
| **Total** | **39** | |

## 3. Test-case matrix

The following table distinguishes automated coverage from the last recorded execution evidence.

| Area / case | Input or condition | Expected result | Actual evidence / status |
|---|---|---|---|
| Arrival process | Positive finite arrival rate and duration | Arrival timestamps are increasing and strictly before the horizon | Covered by arrival tests; last recorded unit run passed |
| Arrival reproducibility | Same seed and parameters | Identical arrival sequence | Covered; last recorded unit run passed |
| High arrival rate | API arrival rate above 10 cars/minute | HTTP 400 validation response | API test exists; execution pending in a fully provisioned environment |
| Short simulation | Small positive duration | Valid run; zero or more arrivals, with no event outside the arrival horizon | Input validation and arrival boundary are covered; rerun pending |
| Triangular service | Ordered min/mode/max values | Samples stay within bounds and follow configured triangular parameters | Covered; last recorded unit run passed |
| Invalid triangular parameters | `min > mode`, `mode > max`, or invalid non-finite values | Configuration rejected with `ValueError` / API validation response | Unit and API validation tests exist; unit execution recorded, API execution pending |
| One pump | `num_pumps = 1` with multiple queued cars | Cars start service in FCFS order; no more than one pump is busy | Covered by queue tests; last recorded unit run passed |
| Eight pumps | Compare the upper supported API scenario | Scenario is included and pump allocation never exceeds configured capacity | 1–8 scenario test and pump-capacity test exist; rerun pending |
| Queue discipline | Multiple/simultaneous arrivals | FCFS order is preserved; equal-time arrivals retain insertion order | Covered by queue tests; last recorded unit run passed |
| Drain behavior | Customers remain in queue or service at observation horizon | Accepted customers finish during drain; observation-window utilization/queue metrics are not extended by drain time | Covered by simulation tests; last recorded unit run passed |
| API health/defaults | GET `/api/health` and `/api/defaults` | Successful JSON responses | Flask tests exist; prior environment could not execute Flask tests |
| API simulation parity | Same valid payload through API and Python engine | API scenario values agree with engine output | Flask test exists; execution pending |
| Invalid API payload | Malformed JSON, non-JSON, booleans/non-finite/non-integer values | HTTP 400 with an explanatory error | Flask tests exist; execution pending |
| Excessive workload | Workload exceeds configured guard | HTTP 400; request is not run | Flask test exists; execution pending |
| CSV export | Valid export request | CSV response with scenario rows | Simulation CSV test exists; API export test execution pending |
| Frontend syntax | `node --check app/static/js/script.js` | No JavaScript syntax error | Prior recorded check passed |
| Frontend asset parity | Compare `app/static` and `public/static` JS/CSS copies | Matching copies | Prior recorded comparison passed; rerun pending |
| UI/backend visual parity | Run a browser scenario and compare displayed values to API JSON | UI values match the same API report | Not browser-tested in the recorded verification; pending |

## 4. Previously recorded execution

The repository's earlier verification notes record:

- 19 simulation/unit tests passed when Flask was unavailable in that isolated environment.
- Six Flask API tests were not executed there because Flask was not installed.
- JavaScript syntax check passed.
- Python source compilation passed.
- Frontend JavaScript and CSS copies were reported byte-identical.

**Important:** Those execution notes predate the current 39-function source inventory. They are historical evidence, not a fresh full-suite run against the current repository state. No claim is made here that all 39 functions or the complete API/browser workflow have passed today.

## 5. Reproduce the checks

From the repository root, activate the project's virtual environment and install the declared dependencies:

```bash
python -m venv .venv
# Windows PowerShell:
.\\.venv\\Scripts\\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

python -m pip install -r requirements.txt
python -m pytest -v
node --check app/static/js/script.js
python -m compileall -q app api simulation tests
```

To start the application:

```bash
python -m app
```

Then check `http://127.0.0.1:5000/api/health`, run a normal scenario from the web interface, inspect the 1–8 pump comparison, and test CSV/JSON export. Compare the displayed scenario values with the corresponding API response before marking UI/backend parity as passed.

## 6. Acceptance status and limitations

- Automated test source exists for arrival, service, queue/pump allocation, simulation, API validation, and CSV output.
- A fresh full `pytest` execution and browser-level UI/API comparison are still required before claiming complete S10 verification.
- The test suite validates a stochastic model; passing tests do not establish that its assumptions match a specific real-world station.
- Do not mark pending checks as passed until the commands above have been run and their outputs reviewed.
