# Full Project Audit Report

## Scope

Audited the uploaded 48-file project archive, including the Flask application, simulation modules, frontend assets, tests, results, documentation, and deployment files. The supplied archive was extracted to a staging directory. The original VS Code workspace on the user's computer is not directly accessible from this environment; modifications in this deliverable apply to the extracted archive only.

## Prioritized findings and fixes

| Priority | Area | Finding | Change |
|---|---|---|---|
| Critical | Simulation engine | The event loop stopped at the observation horizon and omitted waits of customers still queued at that time. | Added a distinct observation phase and drain phase. All accepted customers are served and included in waiting-time statistics. |
| Critical | Metrics | Utilization and queue length must not include drain time. | Snapshot pump utilization and time-weighted queue metrics at the observation horizon before draining. |
| High | Recommendation | SLA feasibility used only the sample mean and ignored sampling uncertainty. | Feasibility now requires the upper endpoint of the 95% confidence interval to meet the SLA. |
| High | Confidence intervals | Previous fixed multipliers were not Student-t critical values for all sample sizes. | Added tabulated t critical values through 30 degrees of freedom and a Cornish-Fisher approximation for larger samples. |
| High | Configuration | NaN/Infinity and non-integer replication/pump settings could pass some checks. | Added finite-number and strict integer validation. |
| High | API | Malformed JSON and wrong content types could fall back to default settings. | API now rejects malformed/non-object JSON and non-JSON content types with JSON 400 responses. |
| High | API workload | No effective cap on aggregate scenario workload. | Added duration, arrival-rate, and estimated-workload limits. |
| High | Frontend | `response.json()` assumed every server response was JSON, causing `Unexpected token '<'` for HTML error pages. | Added content-type-aware response parsing and clearer API/export error messages. |
| Medium | Deployment | No Vercel Python entry point or routing configuration was present. | Added `api/index.py` and `vercel.json`; live deployment remains unverified. |
| Medium | Documentation | Existing result conclusions described censored waiting-time values and testing docs referenced a nonexistent Streamlit test file. | Replaced methodology, results, testing, deployment, API, and user documentation with current verified details. |

## Design preservation

The existing HTML template and CSS were not redesigned. The JavaScript behavior was changed only for API response/error handling. `app/static` and `public/static` JavaScript copies are kept identical; CSS files are unchanged.

## Test evidence

The final simulation-focused suite completed with **19 passed** using `python -m pytest -q --ignore=tests/test_flask_app.py`. Python compile checks, JavaScript syntax validation, and duplicate static-asset parity checks also passed. The full pytest run remains blocked by the missing Flask package in this offline execution environment.

## Remaining verification limits

Flask is declared in `requirements.txt`, but it is not installed in the isolated execution environment and package installation is unavailable because external network access is disabled. Therefore Flask integration tests and a live Vercel deployment could not be executed here. They must be run after installing the requirements in the user's local environment and after deployment.
