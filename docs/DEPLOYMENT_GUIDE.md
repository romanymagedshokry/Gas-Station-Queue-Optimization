# Deployment Guide

## Local Windows setup (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m app
```

Open `http://127.0.0.1:5000/`. Check `http://127.0.0.1:5000/api/health` before running a simulation.

## Vercel configuration

The repository includes `api/index.py` as a Python WSGI entry point and `vercel.json` routes requests through Flask. The Flask application serves its own templates and static assets from `app/templates` and `app/static`.

Deployment steps:

1. Push the project to a Git repository.
2. Import the repository into Vercel.
3. Keep the repository root as the project root.
4. Deploy with the included `vercel.json` and `requirements.txt`.
5. Verify `/`, `/api/health`, `/api/defaults`, `/api/simulate`, and `/api/export/csv` on the deployed URL.

**Deployment is not verified from this workspace.** The Vercel build and live API must be tested in the user's Vercel account. Serverless function execution time and memory limits vary by plan and may be insufficient for large simulation requests. The API applies an estimated workload cap, but that does not override the hosting provider's runtime limits. For sustained or larger experiments, use a persistent Python web service or a background-job architecture and keep the same Flask API contract.

## Security and operations

- Keep Flask debug mode disabled in production.
- Do not commit `.env`, tokens, or credentials.
- Restrict allowed origins if cross-origin access is introduced; same-origin deployment does not require permissive CORS.
- Monitor server logs for simulation failures.
- Re-test the health endpoint and a small simulation after every deployment.
