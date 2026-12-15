from simulation import SimulationConfig, run_simulation


def test_public_run_simulation_returns_standalone_event_trace():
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

    assert result.cars_arrived > 0
    assert result.cars_completed_total == result.cars_arrived
    event_types = {event.event_type for event in result.event_log}
    assert {"Arrival", "Service Start", "Service End", "Departure"} <= event_types


def test_public_run_simulation_defaults_to_minimum_pump_count():
    config = SimulationConfig(
        sim_duration=10.0,
        num_replications=1,
        min_pumps=2,
        max_pumps=2,
    )
    result = run_simulation(config, capture_trace=False)
    assert result.num_pumps == 2
    assert result.event_log == []
