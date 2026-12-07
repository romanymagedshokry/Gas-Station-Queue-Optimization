# Conclusion & Final Verified Findings

## 1. Baseline Experiment Settings
- **Arrival Rate:** `0.85 cars/min` (51 cars/hour)
- **Service Time:** `Triangular(2.0, 3.5, 6.0)` minutes (expected mean = `3.8333 min`)
- **Observation Horizon:** `480.0` minutes (8-hour shift)
- **Replications:** `30` per scenario (Common Random Numbers, `base_seed = 42`)
- **Target SLA:** Average Waiting Time ≤ `2.00 minutes`
- **Recommendation Rule:** the upper endpoint of the 95% confidence interval for the mean waiting time must be ≤ 2.00 minutes.

## 2. Final Results
See [`FINAL_RESULTS.md`](FINAL_RESULTS.md) for the full table. The smallest scenario satisfying the conservative confidence-bound rule is **5 pumps**. Its mean waiting time is `0.3883` minutes and its upper 95% confidence bound is `0.4427` minutes. Four pumps have a mean of `1.8529` minutes, but an upper confidence bound of `2.2497` minutes, so four pumps do not meet the chosen statistical SLA rule.

## 3. Why the Recommendation Changed
The earlier engine stopped at the observation horizon and omitted the complete waits of customers still queued at that time. The corrected engine stops new arrivals at minute 480, records observation-window metrics, then drains the accepted cohort to completion. All accepted customers' waiting times are included, while utilization and average queue length remain measured over the original 480-minute window.

The corrected analysis therefore reports materially larger waits for overloaded configurations. The previous baseline table should not be used as the final scientific result.
