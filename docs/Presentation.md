# Project Presentation — Gas Station Queue Optimization Simulator

> Slide-by-slide presentation script. The downloadable PowerPoint and PDF versions are provided separately.

## Slide 1 — Gas Station Queue Optimization Simulator
**Discrete-Event Simulation for Pump Capacity Planning**  
S1 — Team Leader & Project Management

## Slide 2 — The Operational Problem
- Too few pumps can create long queues and high waiting times.
- Too many pumps can leave resources underused.
- Compare pump configurations and choose the smallest one that meets the waiting-time target.
- The decision must come from repeated simulation experiments, not a preselected answer.

## Slide 3 — Model Scope and Assumptions
- Vehicle arrivals follow a homogeneous Poisson process.
- Inter-arrival times follow an Exponential distribution.
- Fueling durations follow a Triangular distribution (minimum, most likely mode, maximum).
- One infinite-capacity FCFS queue feeds homogeneous pumps.
- All time values use minutes; arrival rate uses cars/minute.

## Slide 4 — Baseline Experiment Inputs
- Arrival rate: 0.85 cars/minute (51 cars/hour).
- Service time: Triangular(2.0, 3.5, 6.0) minutes; mean = 3.8333 minutes.
- Observation horizon: 480 minutes; 30 replications; base seed = 42.
- Pump scenarios: 1–8; waiting-time target: 2.0 minutes.
- Common random numbers support paired, reproducible scenario comparisons.

## Slide 5 — Discrete-Event Workflow
1. Generate vehicle arrival events and place them in the event calendar.
2. If a pump is free, begin service; otherwise join the FCFS queue.
3. On service completion, release the pump and serve the next waiting vehicle.
4. Stop new arrivals at the 480-minute observation horizon.
5. Drain the system until every accepted vehicle has completed service.

## Slide 6 — Drain Policy
- New arrivals stop at the configured observation horizon.
- Vehicles already accepted continue waiting or receiving service until all are completed.
- Full waiting times are included for the accepted customer cohort.
- Queue length and pump utilization are measured over the original 480-minute observation window.
- This prevents customers waiting at the horizon from being silently excluded.

## Slide 7 — Metrics and Decision Rule
- Average waiting time and its 95% confidence interval.
- Pump utilization, average queue length, and maximum queue length.
- Cars served by the horizon and during the drain phase.
- Select the smallest pump count whose upper 95% confidence bound for mean waiting time is ≤ 2.0 minutes.
- The recommendation is calculated from results, not hard-coded.

## Slide 8 — Baseline Results
- 4 pumps: mean wait = 1.8529 minutes; upper 95% bound = 2.2497 minutes — does not pass.
- 5 pumps: mean wait = 0.3883 minutes; upper 95% bound = 0.4427 minutes — passes.
- 5 pumps is the smallest qualifying configuration under the documented conservative rule.
- At 5 pumps, utilization = 65.37%; average queue length = 0.3353.
- These are simulated results under model assumptions, not measurements from a real station.

## Slide 9 — Scenario Comparison

| Pumps | Mean wait (min) | Upper 95% bound (min) | Meets target? |
|---:|---:|---:|:---:|
| 1 | 549.8790 | 569.4639 | No |
| 2 | 155.9528 | 165.6208 | No |
| 3 | 29.6782 | 35.1285 | No |
| 4 | 1.8529 | 2.2497 | No |
| **5** | **0.3883** | **0.4427** | **Yes** |
| 6 | 0.1138 | 0.1310 | Yes |
| 7 | 0.0347 | 0.0421 | Yes |
| 8 | 0.0106 | 0.0142 | Yes |

## Slide 10 — System Architecture
- Frontend: HTML, CSS, and JavaScript collect parameters and display results.
- Backend: Flask validates requests, runs experiments, and returns JSON.
- Simulation: arrival/service models, event calendar, FCFS queue, pump manager, experiment runner, and metrics.
- JSON endpoints and CSV export connect the interface to the simulation engine.

## Slide 11 — S1 Integration Responsibilities
- Maintain shared units, assumptions, parameter names, and output keys.
- Coordinate S2 engine integration with S8 API and S9 frontend contracts.
- Track handoffs, commits/PRs, test evidence, and owner walkthroughs.
- Each member remains responsible for explaining their own component.
- S1 artifacts: `docs/Project_Requirements.md` and `docs/Integration_Checklist.md`.

## Slide 12 — Verification and Limitations
- Automated tests are stored under `tests/`; experiment outputs are under `results/`.
- Run the complete suite with `python -m pytest -v`.
- Current model limitations include no balking/reneging, pump breakdowns, priority classes, or time-varying arrival rates.
- Outputs depend on the selected distributions and parameter assumptions.
- Future work: calibrate using real station data and evaluate richer operating conditions.

## Slide 13 — Conclusion
- Discrete-event modeling represents arrivals, waiting, service, and departures.
- Repeated scenarios quantify waiting time and pump utilization.
- For the documented baseline, 5 pumps is the smallest configuration meeting the conservative 2-minute target.
- The recommendation can change when arrival rates, service times, or the target change.
- Use the model as decision support, not a substitute for real-world validation.

## Slide 14 — References
- Repository: https://github.com/romanymagedshokry/Gas-Station-Queue-Optimization
- `docs/FINAL_RESULTS.md` — baseline experiment and confidence intervals.
- `docs/API_DOCUMENTATION.md` — Flask endpoints and JSON contract.
- `docs/Model_Assumptions.md` and `docs/Parameter_Dictionary.md` — assumptions and parameters.
- `docs/Project_Requirements.md` and `docs/Integration_Checklist.md` — S1 integration artifacts.
