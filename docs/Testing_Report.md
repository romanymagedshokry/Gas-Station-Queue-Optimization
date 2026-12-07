# Testing and Verification Report

## Executed checks

Command:

```bash
python -m pytest -q --ignore=tests/test_flask_app.py
```

Result after the final simulation changes: **19 passed**.

The executed tests cover arrival generation and reproducibility, triangular service-time sampling, event-calendar ordering and validation, FCFS queue behavior, pump allocation and utilization, configuration validation, drain-period accounting, scenario comparison, recommendation logic, and deterministic results.

JavaScript syntax check:

```bash
node --check app/static/js/script.js
```

Result: **passed**.

Static asset parity:

```bash
cmp -s app/static/js/script.js public/static/js/script.js
```

Result: **passed**; the two JavaScript copies are identical. The CSS copies were not modified and remain byte-identical.

## Blocked checks

The full command `python -m pytest -q` could not collect `tests/test_flask_app.py` because Flask is not installed in this isolated environment (`ModuleNotFoundError: No module named 'flask'`). Installing Flask was attempted but package download was unavailable due to disabled network access.

The Flask API tests, browser-level frontend tests, and live Vercel deployment are therefore **not verified here**. Run locally after installing dependencies:

```powershell
python -m pip install -r requirements.txt
python -m pytest -v
python -m app
```

Then verify `/api/health`, `/api/defaults`, a small `/api/simulate` request, and `/api/export/csv` in the browser or an API client.
