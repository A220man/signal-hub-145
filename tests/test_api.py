import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_register_bot():
    response = client.post("/api/v1/bots")
    assert response.status_code == 201
    assert response.json() == {"status": "bot registered", "bot_id": "1"}

def test_list_bots():
    # Register a bot first
    client.post("/api/v1/bots")
    # List bots - should see the registered one
    response = client.get("/api/v1/bots")
    assert response.status_code == 200
    data = response.json()
    assert "bots" in data
    assert len(data["bots"]) >= 1
    assert data["bots"][0]["status"] == "registered"
