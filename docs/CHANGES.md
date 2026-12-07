# Change Log for the Finalized Project Copy

## Simulation and statistics
- `simulation/simulation_engine.py`: separated observation and drain phases; waiting-time and time-in-system measures now include the full accepted arrival cohort; added horizon and drain counts, drain duration, throughput, and idle-time reporting.
- `simulation/queue_manager.py`: time-weighted queue length and queue timeline are clipped to the observation horizon.
- `simulation/config.py`: rejects non-finite numeric values and non-integer count/seed/pump settings.
- `simulation/event_calendar.py`: validates finite event times and positive finite service durations.
- `simulation/arrival_model.py`, `simulation/service_model.py`, `simulation/pump_manager.py`: strengthened direct model/resource validation.
- `simulation/metrics.py`: adds standard error, Student-t-based 95% confidence intervals, confidence bounds, and additional aggregate metrics.
- `simulation/results_analysis.py`: requires the upper 95% confidence bound to meet the waiting-time SLA before a scenario is considered feasible.
- `simulation/experiment_runner.py`: exports the expanded validated metrics to CSV and JSON.

## Application and frontend
- `app/routes.py`: strict JSON parsing, numeric validation, workload limits, JSON error responses, and expanded CSV export.
- `app/app.py`: API-specific JSON error handlers, request-size limit, and production-safe debug default.
- `app/static/js/script.js` and `public/static/js/script.js`: content-type-aware API response handling and clearer network/export errors. No visual redesign.
- `api/index.py`, `vercel.json`: Vercel Python WSGI entry point and routing configuration.

## Tests
- `tests/test_config.py`: finite-value, integer, and Student-t interval checks.
- `tests/test_event_calendar.py`: event ordering and invalid event validation.
- `tests/test_queue.py`: observation-window queue integral and drain clipping.
- `tests/test_service.py`, `tests/test_arrival.py`: non-finite parameter checks.
- `tests/test_simulation.py`: drain accounting, full customer cohort, and horizon metrics.
- `tests/test_flask_app.py`: malformed JSON, content type, non-finite, non-integer, and workload-limit API tests (present but not executable in the current environment because Flask is unavailable).

## Documentation and results
- Updated `README.md` and existing `docs/Conclusion.md`, `docs/Model_Assumptions.md`, `docs/Project_Overview.md`, `docs/Testing_Report.md`.
- Added `docs/FULL_AUDIT_REPORT.md`, `docs/STATISTICAL_METHODOLOGY.md`, `docs/API_DOCUMENTATION.md`, `docs/FINAL_RESULTS.md`, `docs/DEPLOYMENT_GUIDE.md`, `docs/USER_GUIDE.md`.
- Regenerated `results/scenario_results.csv` and `results/comparison_summary.json` from 30 replications for each of 1–8 pumps using the corrected engine.

## Design preservation
- `app/templates/index.html` unchanged.
- `app/static/css/style.css` unchanged.
- `public/static/css/style.css` unchanged.
- Existing bilingual layout, colors, typography, dashboard sections, and charts are retained.
