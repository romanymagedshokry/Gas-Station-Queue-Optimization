# User Guide

1. Open the simulator home page.
2. Set arrival rate in cars/minute.
3. Set minimum, most-likely, and maximum service duration in minutes. The values must satisfy `min <= mode <= max`.
4. Set the observation duration, replication count, SLA waiting-time target, and random seed.
5. Select Auto or a pump count for the detail panel.
6. Run the simulation to compare all pump scenarios from 1 to 8.
7. Review the recommendation, waiting-time chart, utilization/queue chart, comparison table, selected-scenario pump utilization, queue timeline, and event trace.
8. Export CSV for the scenario comparison or JSON for the full report currently displayed.

## How to interpret the results

- Waiting-time averages include the full wait of every customer who arrived during the configured observation period. Customers still waiting at the horizon are served during a separate drain phase so their waits are not omitted.
- Pump utilization, average queue length, maximum queue length, and throughput are measured only during the configured observation period.
- Cars served means service completions by the observation horizon. Cars completed total includes customers who finish during the drain phase.
- The recommended pump count is the smallest scenario whose upper 95% confidence bound for mean waiting time meets the configured SLA.
- A 95% confidence interval describes uncertainty in the scenario mean; it is not a guarantee for every individual customer.
