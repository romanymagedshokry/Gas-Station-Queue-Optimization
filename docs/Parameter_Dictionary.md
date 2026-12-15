# Parameter Dictionary

This document describes the input parameters used by the Gas Station Queue Optimization Simulator, including their meaning, data type, unit, default value, and validation constraints.

All simulation durations and timestamps are expressed in **minutes**, and the arrival rate is expressed in **cars per minute**.

## Simulation Parameters

| Parameter | Type | Unit | Default Value | Description | Validation / Expected Range |
|---|---|---|---:|---|---|
| arrival_rate | Float | cars/minute | 0.85 | Average vehicle arrival rate (lambda) used by the homogeneous Poisson arrival process. | Must be finite and greater than 0. |
| min_service | Float | minutes | 2.0 | Minimum possible fueling service duration. | Must be finite and greater than 0; must not exceed mode_service. |
| mode_service | Float | minutes | 3.5 | Most likely fueling service duration (the mode of the triangular distribution). | Must satisfy min_service <= mode_service <= max_service. |
| max_service | Float | minutes | 6.0 | Maximum possible fueling service duration. | Must be greater than or equal to mode_service. |
| sim_duration | Float | minutes | 480.0 | Observation horizon for the simulation (8 hours in the baseline experiment). | Must be finite and greater than 0. |
| num_replications | Integer | replications | 30 | Number of independent simulation replications for each pump-count scenario. | Engine range: 1–500. API workload limits may impose a lower practical limit. |
| base_seed | Integer | integer | 42 | Base random seed used to make simulation runs reproducible. | Must be an integer. |
| wait_threshold | Float | minutes | 2.0 | Target average waiting time used when evaluating pump configurations. | Must be finite and greater than 0. |
| min_pumps | Integer | pumps | 1 | Smallest number of pumps included in the comparison. | Must be at least 1 and no greater than max_pumps. |
| max_pumps | Integer | pumps | 8 | Largest number of pumps included in the comparison. | Must be no less than min_pumps; engine constraint is at most 16. The API comparison uses 1–8 pumps. |

## Baseline Experiment Configuration

The documented baseline experiment uses the following values:

| Parameter | Baseline Value |
|---|---:|
| arrival_rate | 0.85 cars/minute |
| min_service | 2.0 minutes |
| mode_service | 3.5 minutes |
| max_service | 6.0 minutes |
| sim_duration | 480.0 minutes |
| num_replications | 30 |
| base_seed | 42 |
| wait_threshold | 2.0 minutes |
| min_pumps | 1 |
| max_pumps | 8 |

## Parameter Relationships and Notes

1. **Triangular service-time parameters:** The values must satisfy min_service <= mode_service <= max_service. An invalid ordering must be rejected during configuration validation.
2. **Arrival rate:** The arrival model uses a homogeneous Poisson process. Inter-arrival times are sampled from an Exponential distribution with rate arrival_rate.
3. **Service duration:** Each service duration is sampled from a Triangular distribution defined by min_service, mode_service, and max_service.
4. **Time units:** Do not mix hours and minutes. For example, the baseline arrival rate is 0.85 cars per minute, not 0.85 cars per hour.
5. **Replications and random seed:** Replications use different seeds derived from the base seed. The documented experiment uses common random numbers to compare pump-count scenarios under matched random arrival and service requirements within each replication.
6. **Pump-count range:** The baseline and API comparison evaluate configurations from 1 through 8 pumps.

## Related Documentation

- [Model Assumptions](Model_Assumptions.md) — describes the simulation assumptions and modeling policies.
- [Testing Report](Testing_Report.md) — records test coverage and verification results.
- [User Guide](USER_GUIDE.md) — explains how to configure and run a simulation.
- [Conclusion](Conclusion.md) — summarizes the verified baseline findings.
