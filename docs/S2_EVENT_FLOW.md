# S2 — Simulation Engine & Discrete-Event Logic

## Responsibility

The S2 engine advances a virtual clock from one scheduled event to the next. It does not iterate over every simulated second or minute. The implementation is independent of Flask.

## Main modules

- `simulation/event_calendar.py`: min-heap Future Event List (FEL), ordered by event time, then event priority, then insertion sequence.
- `simulation/simulation_engine.py`: processes events and coordinates the arrival, service, FCFS queue, and pump modules.
- `simulation/run.py`: public one-replication function, `run_simulation(config)`.
- `simulation/arrival_model.py` (S3): generates Poisson arrivals using exponential inter-arrival times.
- `simulation/service_model.py` (S4): samples service duration from a triangular distribution.
- `simulation/queue_manager.py` and `simulation/pump_manager.py` (S5): manage FCFS waiting and exclusive pump allocation.

## Event lifecycle

1. **ARRIVAL** — an arriving car is recorded. If a pump is idle, the engine allocates it and records **SERVICE_START**; otherwise the car enters the FCFS queue.
2. **SERVICE_START** — recorded when a pump is allocated. The engine schedules a future **SERVICE_END** at current time + sampled service duration.
3. **SERVICE_END** — the pump is released and the completed car's service is recorded.
4. **DEPARTURE** — recorded immediately after service completion.
5. After a pump is released, the first waiting car (if any) is removed from the FCFS queue, allocated that pump, and a new service-end event is scheduled.

The calendar defines all four lifecycle event types. In the current engine, service-start and departure are instantaneous state transitions recorded in the trace; arrival and service-end are the events that drive the future-event loop.

## Same-time ordering

The calendar gives service completion higher priority than a new arrival at the same timestamp. Therefore a pump finishing at time *t* is freed before a car arriving at time *t* is handled. A monotonically increasing sequence number makes ties deterministic.

## Observation horizon and drain

Arrivals are generated strictly before `sim_duration`. Events at or before the horizon contribute to horizon metrics. After the horizon, the engine stops generating arrivals but drains cars already accepted into the system, so their service completions are not lost. The result distinguishes horizon metrics from total completions during the drain.

## Run without Flask

From the repository root:

```bash
python -m simulation.s2_demo
```

Or call the public function from Python:

```python
from simulation import SimulationConfig, run_simulation

config = SimulationConfig(sim_duration=60, min_pumps=2, max_pumps=2)
result = run_simulation(config, num_pumps=2, capture_trace=True)

print(result.cars_arrived)
for event in result.event_log:
    print(event.time, event.event_type, event.car_id)
```

The returned `ReplicationResult` contains aggregate metrics. Set `capture_trace=True` to include the event log, queue timeline, and waiting-time samples.

## Acceptance checks

- Event calendar returns events in chronological order and applies deterministic priority for equal timestamps.
- A pump cannot be allocated while busy; the pump manager raises an error if a second service is started on the same pump.
- A car enters service only after its arrival and, when queued, after dequeueing under FCFS.
- The observation phase processes events only through the configured horizon; the drain phase completes already-arrived cars without generating new arrivals.
- The public API and demo run with Python imports only; Flask is not required.
