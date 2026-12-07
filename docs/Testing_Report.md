# Testing and Verification Report

## Test inventory

The repository contains **25 test functions** across seven test modules:

| Test module | Test functions |
|---|---:|
| `test_arrival.py` | 3 |
| `test_config.py` | 3 |
| `test_event_calendar.py` | 2 |
| `test_flask_app.py` | 6 |
| `test_queue.py` | 3 |
| `test_service.py` | 3 |
| `test_simulation.py` | 5 |
| **Total** | **25** |

## Executed checks

Command:

```bash
python -m pytest -q --ignore=tests/test_flask_app.py
```

Result in the supplied archive verification environment: **19 passed**.

The executed tests cover arrival generation and reproducibility, triangular service-time sampling, event-calendar ordering and validation, FCFS queue behavior, pump allocation and utilization, configuration validation, drain-period accounting, scenario comparison, recommendation logic, and deterministic results.

JavaScript syntax check:

```bash
node --check app/static/js/script.js
```

Result: **passed**.

Static asset parity:

```bash
cmp -s app/static/js/script.js public/static/js/script.js
cmp -s app/static/css/style.css public/static/css/style.css
```

Result: **passed**; both JavaScript and CSS copies are byte-identical.

Python source compilation check:

```bash
python -m compileall -q app api simulation tests
```

Result: **passed**.

## Blocked checks

The full command `python -m pytest -q` could not collect `tests/test_flask_app.py` in the isolated verification environment because Flask is not installed (`ModuleNotFoundError: No module named 'flask'`). Therefore, the six Flask API tests are **not verified** in this environment. This is an environment/dependency limitation, not a recorded test failure.

Install the project dependencies and run the complete suite locally:

```powershell
python -m pip install -r requirements.txt
python -m pytest -v
python -m app
```

Then verify `/api/health`, `/api/defaults`, a small `/api/simulate` request, and `/api/export/csv` in a browser or API client.

## Verification scope

The checks above were run against the supplied ZIP archive. Browser-level frontend behavior and the live Vercel deployment were not tested as part of this verification. Do not interpret the 19 passing tests as a full 25-test pass; the six Flask tests remain pending until dependencies are installed and the full suite is run.
