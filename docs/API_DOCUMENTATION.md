# API Documentation

All API request bodies must use `Content-Type: application/json`. API errors return JSON objects with an `error` field.

## `GET /api/health`

Returns `{"status":"ok","engine":"discrete-event-simulation"}` when the Flask process is responsive. This is a process health check, not a guarantee that a full experiment can complete within a hosting provider's execution limit.

## `GET /api/defaults`

Returns the validated default simulation configuration, including units and theoretical distribution means.

## `POST /api/simulate`

Runs all configured pump scenarios and returns configuration, recommendation, scenario summaries, first-replication traces, and replication summaries.

Example request:

```json
{
  "arrival_rate": 0.85,
  "min_service": 2.0,
  "mode_service": 3.5,
  "max_service": 6.0,
  "sim_duration": 480,
  "num_replications": 30,
  "base_seed": 42,
  "wait_threshold": 2.0,
  "selected_pumps": null
}
```

Limits include 1–500 replications in the simulation configuration, 1–8 pump scenarios in the API, duration no greater than 10,080 minutes, arrival rate no greater than 10 cars/minute, and an estimated aggregate workload cap of one million arrivals across all scenarios and replications. Requests with non-finite numbers, invalid ranges, non-integer counts, malformed JSON, or non-object bodies are rejected with HTTP 400.

## `POST /api/export/csv`

Accepts the same configuration fields and returns `text/csv` with one row per pump scenario. The export includes the waiting-time confidence interval, utilization, queue metrics, throughput, service metrics, horizon/drain counts, and SLA feasibility.

## Error behavior

- `400`: invalid content type, malformed JSON, invalid parameter, or request workload above configured limits.
- `404` / other HTTP errors: JSON error response for `/api/` paths.
- `500`: generic JSON error response; detailed exception information is written to server logs and not exposed to the client.
