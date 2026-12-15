"""Small command-line demonstration of the S2 event engine.

Run from the repository root:
    python -m simulation.s2_demo
"""

from simulation.config import SimulationConfig
from simulation.run import run_simulation


def main() -> None:
    config = SimulationConfig(
        arrival_rate=0.35,
        min_service=2.0,
        mode_service=3.0,
        max_service=4.0,
        sim_duration=20.0,
        num_replications=1,
        base_seed=7,
        min_pumps=1,
        max_pumps=1,
    )
    result = run_simulation(config, capture_trace=True)

    print("S2 DISCRETE-EVENT DEMO")
    print(f"Arrivals: {result.cars_arrived}")
    print(f"Completed by horizon: {result.cars_served_by_horizon}")
    print(f"Completed including drain: {result.cars_completed_total}")
    print("\nFirst event records:")
    for event in result.event_log[:20]:
        pump = f", pump={event.pump_id}" if event.pump_id is not None else ""
        print(
            f"t={event.time:7.3f} | {event.event_type:13s} | "
            f"car={event.car_id}{pump} | queue={event.queue_length}"
        )

    labels = {event.event_type for event in result.event_log}
    if {"Arrival", "Service Start", "Service End", "Departure"}.issubset(labels):
        print("\nPASS: a complete Arrival -> Service Start -> Service End -> Departure cycle was recorded.")
    else:
        print("\nNOTE: the captured trace did not contain every lifecycle stage; increase sim_duration or adjust the seed.")


if __name__ == "__main__":
    main()
