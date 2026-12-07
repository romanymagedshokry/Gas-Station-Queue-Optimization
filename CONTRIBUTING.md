# Contributing

Thank you for helping improve the Gas Station Queue Optimization Simulator.

## Before making changes

1. Read `README.md` and the relevant files under `docs/`.
2. Open an issue for substantial behavior changes so the team can agree on the approach.
3. Keep changes focused and avoid unrelated formatting or generated-file updates.
4. Never commit credentials, `.env` files, personal access tokens, or private data.

## Local development

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m app
```

## Required checks

Run these before opening a pull request:

```powershell
python -m pytest -v
node --check app/static/js/script.js
node --check public/static/js/script.js
```

The GitHub Actions workflow runs the same checks for pushes and pull requests.

## Simulation integrity

- Keep all simulation time units in minutes.
- Preserve the documented Poisson / Exponential arrival model, Triangular service model, FCFS queue discipline, and discrete-event behavior unless a change is explicitly approved.
- Do not hard-code a recommended pump count. The recommendation must be calculated from the configured scenarios and SLA rule.
- If changing metrics, observation-horizon accounting, drain behavior, confidence intervals, or recommendation logic, update the related tests and methodology documentation.
- Keep the frontend result interpretation consistent with the Python engine.
- Do not commit regenerated result files unless the change intentionally updates the documented baseline; explain why in the pull request.

## Pull request expectations

- Explain what changed and why.
- Link the related issue when available.
- Include test results.
- Include screenshots for visible UI changes.
- Call out changes to model assumptions, API fields, or output schemas.
