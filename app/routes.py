"""Flask routes and JSON API for the Gas Station Queue Simulator."""

from __future__ import annotations

import csv
import io
import logging
import math
from typing import Any

from flask import Blueprint, Response, jsonify, render_template, request
from werkzeug.exceptions import BadRequest

from simulation.config import SimulationConfig
from simulation.experiment_runner import ExperimentRunner

bp = Blueprint("main", __name__)
logger = logging.getLogger(__name__)


def _strict_float(value: Any, name: str, default: float) -> float:
    if value is None:
        return default
    if isinstance(value, bool):
        raise ValueError(f"{name} must be a number, not a boolean.")
    try:
        parsed = float(value)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError(f"{name} must be a number.") from exc
    if not math.isfinite(parsed):
        raise ValueError(f"{name} must be finite.")
    return parsed


def _strict_int(value: Any, name: str, default: int) -> int:
    if value is None:
        return default
    if isinstance(value, bool):
        raise ValueError(f"{name} must be an integer.")
    if isinstance(value, int):
        return value
    if isinstance(value, float) and math.isfinite(value) and value.is_integer():
        return int(value)
    if isinstance(value, str):
        stripped = value.strip()
        if stripped and (stripped.isdigit() or (stripped.startswith("-") and stripped[1:].isdigit())):
            return int(stripped)
    raise ValueError(f"{name} must be an integer.")


def _parse_config(payload: dict[str, Any]) -> tuple[SimulationConfig, int]:
    """Validate user-controlled values and bound the total API workload."""
    try:
        arrival_rate = _strict_float(payload.get("arrival_rate"), "arrival_rate", 0.85)
        min_service = _strict_float(payload.get("min_service"), "min_service", 2.0)
        mode_service = _strict_float(payload.get("mode_service"), "mode_service", 3.5)
        max_service = _strict_float(payload.get("max_service"), "max_service", 6.0)
        sim_duration = _strict_float(payload.get("sim_duration"), "sim_duration", 480.0)
        num_replications = _strict_int(payload.get("num_replications"), "num_replications", 30)
        base_seed = _strict_int(payload.get("base_seed"), "base_seed", 42)
        wait_threshold = _strict_float(payload.get("wait_threshold"), "wait_threshold", 2.0)
        focus_pump = _strict_int(payload.get("selected_pumps"), "selected_pumps", 0)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError(f"Invalid simulation parameter: {exc}") from exc

    config = SimulationConfig(
        arrival_rate=arrival_rate,
        min_service=min_service,
        mode_service=mode_service,
        max_service=max_service,
        sim_duration=sim_duration,
        num_replications=num_replications,
        base_seed=base_seed,
        min_pumps=1,
        max_pumps=8,
        wait_threshold=wait_threshold,
    )

    if "selected_pumps" in payload and payload["selected_pumps"] is not None and not 1 <= focus_pump <= 8:
        raise ValueError("selected_pumps must be between 1 and 8, or null for Auto.")
    if sim_duration > 10_080:
        raise ValueError("sim_duration cannot exceed 10,080 minutes (7 days) per API request.")
    if arrival_rate > 10:
        raise ValueError("arrival_rate cannot exceed 10 cars/minute.")
    estimated_arrivals = arrival_rate * sim_duration * num_replications * 8
    if estimated_arrivals > 1_000_000:
        raise ValueError("Requested experiment is too large. Reduce duration, arrival rate, or replications.")
    return config, focus_pump


def _read_json_object() -> dict[str, Any]:
    if not request.is_json:
        raise ValueError("Content-Type must be application/json.")
    try:
        payload = request.get_json(silent=False)
    except BadRequest as exc:
        raise ValueError("Request body contains invalid JSON.") from exc
    if not isinstance(payload, dict):
        raise ValueError("Request body must be a JSON object.")
    return payload


@bp.get("/")
def index() -> str:
    return render_template("index.html")


@bp.get("/api/health")
def health() -> Response:
    return jsonify({"status": "ok", "engine": "discrete-event-simulation"})


@bp.get("/api/defaults")
def defaults() -> Response:
    return jsonify(SimulationConfig().to_dict())


@bp.post("/api/simulate")
def simulate() -> tuple[Response, int] | Response:
    try:
        payload = _read_json_object()
        config, focus_pump = _parse_config(payload)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400

    try:
        report = ExperimentRunner(config).run_all_scenarios(capture_first_rep_trace=True)
        result = report.to_dict(include_replications=True)
        result["selected_pumps"] = focus_pump or result["default_detail_pump"]
        return jsonify(result)
    except Exception:
        logger.exception("Simulation API failed")
        return jsonify({"error": "Simulation failed. Check server logs for details."}), 500


@bp.post("/api/export/csv")
def export_csv() -> tuple[Response, int] | Response:
    try:
        payload = _read_json_object()
        config, _ = _parse_config(payload)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400

    try:
        report = ExperimentRunner(config).run_all_scenarios(capture_first_rep_trace=False)
        output = io.StringIO()
        fieldnames = [
            "num_pumps", "replications", "avg_waiting_time", "std_waiting_time",
            "standard_error_waiting_time", "ci95_waiting_time", "waiting_time_ci95_lower", "waiting_time_ci95_upper",
            "max_waiting_time_mean", "avg_service_time_mean", "avg_time_in_system_mean",
            "throughput_cars_per_hour_mean", "total_idle_time_mean", "pump_utilization_pct", "avg_queue_length",
            "max_queue_length", "max_queue_length_peak", "cars_arrived_mean", "cars_served",
            "meets_wait_target",
        ]
        writer = csv.DictWriter(output, fieldnames=fieldnames)
        writer.writeheader()
        for scenario in report.scenarios:
            row = scenario.to_dict()
            writer.writerow({key: row[key] for key in fieldnames})
        return Response(
            output.getvalue(),
            mimetype="text/csv",
            headers={"Content-Disposition": "attachment; filename=gas_station_scenario_results.csv"},
        )
    except Exception:
        logger.exception("CSV export failed")
        return jsonify({"error": "CSV export failed. Check server logs for details."}), 500
