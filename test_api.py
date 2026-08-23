from fastapi.testclient import TestClient
from app.main import app, store

client = TestClient(app)

def setup_function():
    store.reset()

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_get_config():
    response = client.get("/v1/config")
    assert response.status_code == 200
    assert response.json()["quality_gate_enabled"] is True

def test_create_flag():
    payload = {
        "name": "new_eval_pipeline",
        "enabled": True,
        "rollout_percentage": 10,
        "description": "Small rollout for a new evaluation pipeline."
    }
    response = client.post("/v1/flags", json=payload)
    assert response.status_code == 200
    assert response.json()["rollout_percentage"] == 10

def test_missing_flag_returns_404():
    response = client.post(
        "/v1/flags/evaluate",
        json={"name": "missing", "subject_id": "user-1"},
    )
    assert response.status_code == 404

def test_full_rollout_evaluation():
    client.post(
        "/v1/flags",
        json={
            "name": "full_rollout",
            "enabled": True,
            "rollout_percentage": 100,
            "description": "Test flag"
        },
    )
    response = client.post(
        "/v1/flags/evaluate",
        json={"name": "full_rollout", "subject_id": "user-1"},
    )
    assert response.status_code == 200
    assert response.json()["enabled"] is True
