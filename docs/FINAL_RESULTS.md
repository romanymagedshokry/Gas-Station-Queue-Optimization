# Final Baseline Results (Verified After Drain-Policy Fix)

## Experimental configuration

- Arrival rate: 0.85 cars/minute (51 cars/hour)
- Service time: Triangular(2.0, 3.5, 6.0) minutes; theoretical mean 3.8333 minutes
- Observation horizon: 480 minutes
- Replications: 30
- Base seed: 42
- SLA: average waiting time no greater than 2.0 minutes
- Pump scenarios: 1 through 8
- Recommendation rule: smallest pump count whose upper 95% confidence bound for mean waiting time is at most 2.0 minutes

## Results

| Pumps | Avg wait (min) | Std dev (min) | 95% CI half-width | 95% CI upper | Utilization | Avg queue | Served by 480 min | Served during drain | SLA |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|:---:|
| 1 | 549.8790 | 52.4553 | 19.5849 | 569.4639 | 99.79% | 143.4327 | 124.33 | 287.77 | No |
| 2 | 155.9528 | 25.8942 | 9.6680 | 165.6208 | 99.49% | 81.4772 | 247.73 | 164.37 | No |
| 3 | 29.6782 | 14.5979 | 5.4503 | 35.1285 | 98.12% | 23.1643 | 367.33 | 44.77 | No |
| 4 | 1.8529 | 1.0630 | 0.3969 | 2.2497 | 81.44% | 1.6160 | 406.93 | 5.17 | No |
| **5** | **0.3883** | **0.1458** | **0.0544** | **0.4427** | **65.37%** | **0.3353** | **408.13** | **3.97** | **Yes** |
| 6 | 0.1138 | 0.0460 | 0.0172 | 0.1310 | 54.52% | 0.0984 | 408.67 | 3.43 | Yes |
| 7 | 0.0347 | 0.0197 | 0.0074 | 0.0421 | 46.75% | 0.0300 | 408.83 | 3.27 | Yes |
| 8 | 0.0106 | 0.0098 | 0.0036 | 0.0142 | 40.91% | 0.0091 | 408.83 | 3.27 | Yes |

The confidence interval upper endpoint is mean plus the reported 95% half-width. All values are regenerated from the final simulation engine and 30 replications; the machine-readable full results are in `results/scenario_results.csv` and `results/comparison_summary.json`.

## Recommendation

**Five pumps** is the smallest configuration whose upper 95% confidence bound (0.4427 minutes) satisfies the 2-minute SLA. Four pumps have a sample mean of 1.8529 minutes, but their upper confidence bound is 2.2497 minutes and therefore does not meet the conservative criterion.

## Interpretation

The drain phase has a large impact on overloaded configurations. At one pump, an average of 287.77 customers per replication are still waiting at the 480-minute observation horizon and complete service during the drain. Those customers' full waiting times are included in the reported average wait. Utilization and queue-length statistics remain measured over the original 480-minute operating window.
