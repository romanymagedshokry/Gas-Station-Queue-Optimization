# Project Overview — Gas Station Queue Optimization Simulator

## Problem and objective
The simulator evaluates how many homogeneous fuel pumps are needed to keep customer waiting time within a configured service-level target. It compares pump counts 1–8 using Discrete-Event Simulation and repeated stochastic experiments.

## Models
- Poisson arrivals generated through Exponential inter-arrival times.
- Independent Triangular service durations.
- One shared FCFS queue feeding multiple pumps.
- Heap-based future event calendar.
- Common Random Numbers for paired scenario inputs.

## Observation and drain workflow
The configured duration is an observation horizon. Arrivals stop at that time, but the engine continues processing customers already accepted until the system empties. Waiting-time statistics include the complete wait of every arrival in the observation cohort. Queue length and pump utilization are measured only over the observation horizon. The report distinguishes customers served by the horizon from customers completed during drain.

## Reported measures
Average and maximum waiting time, average service time, average time in system, pump utilization, per-pump utilization, time-weighted average queue length, maximum queue length, throughput, idle pump time, horizon customer counts, and drain duration.

## Recommendation
The smallest pump count is recommended only when its upper 95% confidence bound for mean waiting time is no greater than the configured SLA. See `FINAL_RESULTS.md` for the final baseline experiment.
