# S5 — FCFS Queue & Pump Allocation

## Responsibility

S5 manages waiting vehicles and fuel-pump resources. It follows **First Come, First Served (FCFS)**: a vehicle that joins the queue earlier must be selected before vehicles that join later.

## Implementation files

- `simulation/queue_manager.py`: stores waiting vehicles in a FIFO deque. Each `QueuedCar` keeps its `car_id`, `arrival_time`, and `service_time`. The arrival timestamp is retained so the engine can calculate waiting time when service starts.
- `simulation/pump_manager.py`: creates the configured number of pumps. Each pump records whether it is busy, the car currently using it, its service start time, and accumulated busy time.
- `simulation/simulation_engine.py`: connects the two managers. On arrival, it allocates an available pump or enqueues the car. On service completion, it releases the pump and immediately assigns the oldest queued car to the newly available pump.

## Main workflow

1. A car arrives at simulation time `t`.
2. If a pump is available, `PumpManager.allocate_pump` reserves it and service starts immediately.
3. If every pump is busy, the engine calls `FCFSQueueManager.enqueue`.
4. At service completion, `PumpManager.release_pump` frees the resource.
5. The engine calls `FCFSQueueManager.dequeue` and assigns that oldest waiting car to the freed pump.
6. Waiting time is calculated as `service_start_time - arrival_time`.

The pump manager returns `None` when no pump is free. A pump also rejects a second service start while it is already busy, preventing two cars from using the same pump simultaneously.

## Three-car walkthrough (one pump)

Assume car 1 starts service at minute 0 and needs 5 minutes. Cars 2, 3, and 4 arrive at minutes 1, 2, and 3. The pump is busy, so they wait in this order:

| Time | Event | Pump 1 | Queue after event |
|---:|---|---|---|
| 0 | Car 1 arrives | Serving car 1 | Empty |
| 1 | Car 2 arrives | Busy | 2 |
| 2 | Car 3 arrives | Busy | 2, 3 |
| 3 | Car 4 arrives | Busy | 2, 3, 4 |
| 5 | Car 1 finishes; car 2 starts | Serving car 2 | 3, 4 |
| 7 | Car 2 finishes; car 3 starts | Serving car 3 | 4 |
| 9 | Car 3 finishes; car 4 starts | Serving car 4 | Empty |

The waiting times are: car 2 = 4 minutes, car 3 = 5 minutes, and car 4 = 6 minutes. The service order remains 1, 2, 3, 4.

## Verification

Run the focused S5 tests from the repository root:

```bash
python -m pytest tests/test_queue.py -v
```

The tests cover FIFO ordering, one pump with multiple waiting cars, simultaneous arrivals, multiple pump counts (1–8), empty queues, pump exclusivity, and time-weighted queue/pump statistics.

Run the full suite with:

```bash
python -m pytest -v
```
