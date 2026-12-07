"""Integration tests for Flask backend and API parity with Python engine."""

from app.app import create_app
from simulation.experiment_runner import run_full_experiment


def test_flask_index_and_health() -> None:
    app = create_app()
    client = app.test_client()

    r_home = client.get("/")
    assert r_home.status_code == 200
    assert b"Gas Station Queue Optimization Simulator" in r_home.data

    r_health = client.get("/api/health")
    assert r_health.status_code == 200
    assert r_health.get_json()["status"] == "ok"


def test_flask_simulate_matches_python_engine() -> None:
    app = create_app()
    client = app.test_client()

    payload = {
        "arrival_rate": 0.85,
        "min_service": 2.0,
        "mode_service": 3.5,
        "max_service": 6.0,
        "sim_duration": 480.0,
        "num_replications": 15,
        "base_seed": 42,
        "wait_threshold": 2.0,
    }
    resp = client.post("/api/simulate", json=payload)
    assert resp.status_code == 200
    api_data = resp.get_json()

    direct = run_full_experiment(**payload).to_dict(include_replications=True)
    assert api_data["scenarios"] == direct["scenarios"]
    assert api_data["recommendation"] == direct["recommendation"]


def test_flask_validation_errors_and_csv_export() -> None:
    app = create_app()
    client = app.test_client()

    bad = client.post(
        "/api/simulate",
        json={"min_service": 5.0, "mode_service": 3.0, "max_service": 6.0},
    )
    assert bad.status_code == 400
    assert "error" in bad.get_json()

    bad_pump = client.post("/api/simulate", json={"selected_pumps": 9})
    assert bad_pump.status_code == 400

    csv_resp = client.post("/api/export/csv", json={"num_replications": 5})
    assert csv_resp.status_code == 200
    lines = csv_resp.data.decode("utf-8").strip().splitlines()
    assert len(lines) == 9  # header + 8 pump scenarios


def test_flask_rejects_malformed_and_non_json_requests():
    app = create_app()
    client = app.test_client()

    malformed = client.post("/api/simulate", data="{bad json", content_type="application/json")
    assert malformed.status_code == 400
    assert "error" in malformed.get_json()

    wrong_type = client.post("/api/simulate", data="{}", content_type="text/plain")
    assert wrong_type.status_code == 400
    assert "error" in wrong_type.get_json()


def test_flask_rejects_non_finite_and_non_integer_parameters():
    app = create_app()
    client = app.test_client()

    non_finite = client.post("/api/simulate", json={"arrival_rate": float("nan")})
    assert non_finite.status_code == 400

    non_integer = client.post("/api/simulate", json={"num_replications": 2.5})
    assert non_integer.status_code == 400


def test_flask_rejects_excessive_workload():
    app = create_app()
    client = app.test_client()
    response = client.post("/api/simulate", json={"sim_duration": 10080, "num_replications": 500})
    assert response.status_code == 400
    assert "error" in response.get_json()
