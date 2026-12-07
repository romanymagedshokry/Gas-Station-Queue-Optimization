# Statistical Methodology and Observation-Horizon Policy

## Model inputs

The default experiment uses a homogeneous Poisson arrival process with rate `lambda = 0.85 cars/minute`, exponential inter-arrival times, and independent triangular service times `Triangular(2.0, 3.5, 6.0)` minutes. The observation horizon is 480 minutes, with 30 replications and base seed 42.

For every replication, the arrival stream and the service requirement assigned to each arriving car are generated before the pump scenarios are run. Scenario `c` therefore sees the same customer arrivals and service requirements as every other pump-count scenario in the same replication. Replication `r` uses a deterministic seed derived from `base_seed + r`; separate RNG streams are used for arrivals and service durations.

## Observation and drain phases

The configured simulation duration `H` is the observation horizon, not a forced abandonment time.

1. Generate all arrivals with arrival time strictly less than `H`.
2. Process all arrival and service-completion events at or before `H`.
3. At `H`, snapshot the number waiting, number in service, completed customers, pump busy time, and the queue-length integral.
4. Stop generating arrivals and continue processing service completions until every customer accepted during `[0, H)` has completed. This is the drain phase.
5. Report customer waiting-time outcomes for the entire arrival cohort, including customers whose service begins during the drain. Report pump utilization, average queue length, peak queue length, and throughput using the observation window only.

This avoids right-censoring the waiting-time sample by omitting customers still queued at `H`. The drain duration is reported separately and is never added to the utilization or time-average queue denominator.

## Metric definitions

For each customer `i` arriving during `[0, H)`:

- Waiting time: `Wq_i = service_start_i - arrival_i` (full wait, even if service starts after `H`).
- Time in system: `Wi_i = Wq_i + service_time_i`.

Customer-cohort metrics:

- Average waiting time: `sum(Wq_i) / number_of_arrivals`.
- Maximum waiting time: maximum `Wq_i` over the full arrival cohort.
- Average service time: mean sampled service duration for the full arrival cohort.
- Average time in system: mean `Wi_i` for the full arrival cohort.

Observation-window metrics:

- Average queue length: `integral_0^H Q(t) dt / H`.
- Pump utilization: total busy pump-time intersecting `[0, H)` divided by `number_of_pumps * H`.
- Throughput: customers whose service completed by `H`, divided by `H`, expressed as cars/hour.
- Total idle time: `number_of_pumps * H - total busy pump-time in [0, H)`.
- Maximum queue length: peak waiting-line length observed during `[0, H)`.

Counts are distinguished explicitly:

- `cars_arrived`: customers accepted during the observation horizon.
- `cars_served` / `cars_served_by_horizon`: service completions by `H` (preserves the original dashboard meaning).
- `cars_served_during_drain`: additional completions after `H`.
- `cars_completed_total`: all customers from the arrival cohort, after draining.
- `cars_waiting_at_horizon` and `cars_in_service_at_horizon`: state snapshot at `H`.

## Replication statistics and confidence intervals

Scenario summaries are calculated from replication-level metric values. The sample standard deviation uses denominator `n - 1`; standard error is `s / sqrt(n)` and is returned as `standard_error_waiting_time`. The two-sided 95% confidence interval is `mean +/- t_(0.975, n-1) * standard_error`. Exact tabulated Student-t critical values are used through 30 degrees of freedom; a Cornish-Fisher approximation is used for larger degrees of freedom. With one replication, variance and interval width are reported as zero because sample variance cannot be estimated; this is a limitation, not evidence of zero uncertainty.

## Pump recommendation rule

The configured SLA is an upper bound on average customer waiting time. A pump scenario is feasible only if the **upper endpoint** of its replication-based 95% confidence interval is less than or equal to the SLA. The recommendation is the smallest feasible pump count. If no scenario is feasible, no pump count is recommended and the lowest observed mean is reported for context.

This is a conservative decision rule based on the confidence interval for the mean. It is not a prediction interval for individual customer waits and does not guarantee that every customer waits less than the SLA.

## Assumptions and limitations

- One infinite-capacity FCFS waiting line feeds homogeneous pumps.
- No balking, reneging, priority customers, refueling choice, pump failures, or staffing constraints are modeled.
- Arrival rate and service-time distribution are stationary during each run.
- Customer service times are independent of arrival times and other customers' service times.
- Common Random Numbers improve paired scenario comparisons, but confidence intervals currently summarize each scenario's replication-level mean rather than a paired difference interval.
