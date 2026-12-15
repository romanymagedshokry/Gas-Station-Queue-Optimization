# Model Assumptions

This document explains the probability models and operating rules implemented by the Gas Station Queue Optimization Simulator. The simulation clock and all durations are measured in **minutes**.

## 1. Vehicle arrivals: Homogeneous Poisson Process

Vehicle arrivals are represented by a homogeneous Poisson process with a constant rate, \(\lambda\), measured in cars per minute. For an interval of length \(t\), the number of arrivals is modeled as \(N(t) \sim \operatorname{Poisson}(\lambda t)\).

The model assumes independent increments and a constant average arrival intensity during the observation window. It does not model rush-hour patterns or other time-varying arrival rates.

## 2. Inter-arrival times: Exponential Distribution

The time between consecutive arrivals is sampled independently from an exponential distribution with rate \(\lambda\): \(T \sim \operatorname{Exponential}(\lambda)\), with mean \(E[T] = 1/\lambda\).

The implementation generates an inter-arrival gap, adds it to the simulation clock, and accepts the arrival only when its timestamp is strictly less than the configured observation horizon. A fixed random seed makes the generated sequence reproducible.

## 3. Fueling service: Triangular Distribution

Each vehicle receives an independently sampled service duration from \(S \sim \operatorname{Triangular}(a,m,b)\), where:

- \(a\): minimum service duration (`min_service`).
- \(m\): most likely service duration / mode (`mode_service`).
- \(b\): maximum service duration (`max_service`).

The required ordering is \(a \le m \le b\). The theoretical mean is \(E[S] = (a+m+b)/3\). The model uses one advancing random stream per replication rather than reseeding for each customer. A degenerate case where minimum equals maximum returns that constant duration.

## 4. Queue discipline: First Come, First Served (FCFS)

All waiting vehicles share one logical queue. The vehicle that joins first is the next vehicle assigned when a pump becomes idle. Pumps are homogeneous, and the pump manager assigns an available pump according to its implemented allocation order.

The model assumes an unlimited waiting line. Customers do not balk before joining or renege after joining. There are no priority classes.

## 5. Discrete-Event Simulation (DES)

The system advances from one scheduled event to the next rather than updating every minute or second. The event calendar orders events by event time and the defined tie-breaking priority.

The main event flow is:

1. **Arrival:** a vehicle enters the system.
2. **Service start:** if a pump is available, the vehicle starts service; otherwise it joins the FCFS queue.
3. **Service completion / departure:** the vehicle leaves service and the pump becomes available; the next queued vehicle may start service.

This event-driven approach avoids processing time steps at which no state change occurs.

## 6. Replications and reproducibility

A replication is one complete stochastic run for a particular pump-count scenario. The experiment runner repeats scenarios using distinct deterministic seeds derived from `base_seed`.

The implementation uses **Common Random Numbers (CRN)**: within the same replication index, pump-count scenarios share the same generated arrival times and customer service requirements. This supports a fairer scenario comparison by reducing variation caused solely by different random input streams. Different replication indices use different seeds.

The report aggregates replication-level results and estimates uncertainty in the mean waiting time. The recommendation rule uses the upper endpoint of the 95% confidence interval, not only the point estimate.

## 7. Observation horizon and drain policy

New arrivals are generated only before the configured observation horizon. At the horizon, the accepted customer cohort is fixed. The engine then continues processing service completions until all accepted customers have completed (the **drain phase**).

- Waiting times include the complete waits of all customers accepted during the observation period, including customers still waiting at the horizon.
- Pump utilization, time-average queue length, peak queue length, and throughput are measured over the configured observation interval, not extended by the drain phase.
- The report distinguishes completions by the observation horizon from completions during drain.

## 8. Simplifying assumptions and limitations

- Arrival intensity is constant during a run.
- Service durations are independent triangular samples and do not depend on vehicle type or fuel quantity.
- Pumps are identical and do not fail or undergo maintenance.
- The queue has unlimited capacity and follows FCFS.
- Customers do not abandon the queue.
- The model does not include payment delays, traffic outside the station, staffing constraints, fuel shortages, or observed real-station calibration data.

Results should be interpreted as outputs of the stated simulation model, not direct predictions or measurements for every real gas station.

## 9. Parameter reference

See [Parameter Dictionary](Parameter_Dictionary.md) for every input's type, unit, default value, validation rule, and baseline configuration.
