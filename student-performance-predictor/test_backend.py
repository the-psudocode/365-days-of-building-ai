import pytest
from fastapi.testclient import TestClient

import backend
import database


@pytest.fixture()
def client(tmp_path, monkeypatch):
    """Create a TestClient backed by a fresh temporary SQLite database."""
    test_db_path = tmp_path / "test_predictions.db"
    monkeypatch.setattr(database, "DB_PATH", test_db_path)
    database.init_db()
    return TestClient(backend.app)


def test_health_check(client):
    """GET / should return HTTP 200 and an ok status."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_predict_and_persist(client):
    """POST /predict should return a valid score (0–100) and save to SQLite."""
    payload = {
        "student_name": "  Aarav  ",
        "study_hours": 6.0,
        "attendance": 85.0,
        "previous_score": 75.0,
        "sleep_hours": 7.0,
        "assignment_completion": 88.0,
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 200

    data = response.json()
    assert data["student_name"] == "Aarav"
    assert 0.0 <= data["predicted_score"] <= 100.0
    assert "id" in data
    assert "created_at" in data

    history = client.get("/predictions").json()
    assert history["count"] == 1
    assert history["predictions"][0]["student_name"] == "Aarav"


def test_predict_invalid_range_returns_422(client):
    """Out-of-range features should be rejected by Pydantic with HTTP 422."""
    payload = {
        "student_name": "Aarav",
        "study_hours": 6.0,
        "attendance": 150.0,
        "previous_score": 75.0,
        "sleep_hours": 7.0,
        "assignment_completion": 88.0,
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 422
    assert client.get("/predictions").json()["count"] == 0


def test_predict_blank_name_returns_400(client):
    """Whitespace-only student names should be rejected with HTTP 400."""
    payload = {
        "student_name": "   ",
        "study_hours": 6.0,
        "attendance": 85.0,
        "previous_score": 75.0,
        "sleep_hours": 7.0,
        "assignment_completion": 88.0,
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 400


def test_clear_predictions(client):
    """GET should return newest first and DELETE should clear all records."""
    base_payload = {
        "study_hours": 5.0,
        "attendance": 80.0,
        "previous_score": 70.0,
        "sleep_hours": 7.0,
        "assignment_completion": 80.0,
    }
    client.post("/predict", json={**base_payload, "student_name": "Riya"})
    client.post("/predict", json={**base_payload, "student_name": "Kabir"})

    history = client.get("/predictions").json()
    assert history["count"] == 2
    assert history["predictions"][0]["student_name"] == "Kabir"

    delete_response = client.delete("/predictions")
    assert delete_response.status_code == 200

    after_delete = client.get("/predictions").json()
    assert after_delete["count"] == 0
    assert after_delete["predictions"] == []