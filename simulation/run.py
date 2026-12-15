"""Public standalone API for running one simulation replication (S2).

This module deliberately has no Flask or web-interface dependencies.
"""

from __future__ import annotations

from simulation.config import SimulationConfig
from simulation.simulation_engine import GasStationSimulator, ReplicationResult


def run_simulation(
    config: SimulationConfig,
    num_pumps: int | None = None,
    replication_index: int = 0,
    seed: int | None = None,
    capture_trace: bool = True,
) -> ReplicationResult:
    """Run one replication and return its detailed result.

    Args:
        config: Validated simulation configuration.
        num_pumps: Pump count for this run. Defaults to config.min_pumps.
        replication_index: Zero-based replication index used for deterministic seeds.
        seed: Optional explicit random seed; otherwise config.base_seed + index is used.
        capture_trace: Include event log, queue timeline, and waiting-time samples.

    Returns:
        A ReplicationResult containing summary metrics and optional event trace.
    """
    if not isinstance(config, SimulationConfig):
        raise TypeError("config must be a SimulationConfig instance.")
    if isinstance(replication_index, bool) or not isinstance(replication_index, int) or replication_index < 0:
        raise ValueError("replication_index must be a non-negative integer.")

    pumps = config.min_pumps if num_pumps is None else num_pumps
    return GasStationSimulator(config, num_pumps=pumps).run_replication(
        replication_index=replication_index,
        seed=seed,
        capture_trace=capture_trace,
    )
