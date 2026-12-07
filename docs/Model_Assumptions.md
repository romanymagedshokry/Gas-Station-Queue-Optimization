# Model Assumptions & Parameter Dictionary

## 1. Core Modeling Assumptions
- **Unified Time Unit:** All durations and timestamps use minutes; arrival rate uses cars/minute.
- **Arrival Process:** Homogeneous Poisson process with rate `lambda > 0`; inter-arrival times are i.i.d. Exponential(`lambda`).
- **Service Time:** Independent Triangular(`min_service`, `mode_service`, `max_service`) service durations.
- **Queue Discipline:** Infinite-capacity FCFS single waiting line feeding all pumps.
- **Resources:** Pumps are homogeneous; an arrival takes the lowest-index idle pump if available.
- **Customer cohort:** All arrivals strictly before the observation horizon are accepted; no new arrivals are generated during drain.
- **Drain policy:** Continue service completions after the observation horizon until every accepted customer has completed. Full customer waits include any time spent waiting after the horizon.
- **Observation metrics:** Pump utilization, time-average queue length, peak queue length, and throughput use only the configured observation interval.
- **CRN:** Each replication uses deterministic arrival and service RNG streams. All pump-count scenarios within a replication use the same arrival and service requirements. Replications use different seeds.
- **No balking/reneging:** Customers do not leave the queue. There is no finite queue capacity, pump breakdown, priority class, or time-varying arrival rate.

## 2. Parameter Dictionary

| Parameter | Type | Unit | Default | Constraint |
|---|---|---|---:|---|
| `arrival_rate` | float | cars/minute | 0.85 | finite and > 0 |
| `min_service` | float | minutes | 2.0 | finite and > 0 |
| `mode_service` | float | minutes | 3.5 | min ≤ mode ≤ max |
| `max_service` | float | minutes | 6.0 | ≥ mode |
| `sim_duration` | float | minutes | 480.0 | finite and > 0 |
| `num_replications` | int | count | 30 | 1–500 in engine; API workload capped |
| `base_seed` | int | integer | 42 | integer |
| `wait_threshold` | float | minutes | 2.0 | finite and > 0 |
| `min_pumps` / `max_pumps` | int | pumps | 1 / 8 | 1 ≤ min ≤ max ≤ 16 (API uses 1–8) |
