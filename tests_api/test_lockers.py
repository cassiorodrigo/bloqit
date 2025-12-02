import pytest
from fastapi.testclient import TestClient
from fastapi import FastAPI

from src.routers.lockers import lockers_router


app = FastAPI()
app.include_router(lockers_router)

client = TestClient(app)

def test_get_all_lockers():
    response = client.get("/lockers/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    if data:
        locker = data[0]
        assert "id" in locker  # adjust fields based on Locker definition
        assert "isOccupied" in locker

def test_get_locker_by_id():
    # Replace with valid locker ID or mock data layer for proper isolation
    known_id = "8b4b59ae-8de5-4322-a426-79c29315a9f1"
    response = client.get(f"/lockers/{known_id}")
    assert response.status_code == 200
    locker = response.json()
    assert locker.get("id") == known_id

    # Test invalid locker ID returns expected error
    unknown_id = "invalid-locker-id"
    response = client.get(f"/lockers/{unknown_id}")
    assert response.status_code == 404

def test_get_available_lockers():
    response = client.get("/lockers/available")
    assert response.status_code == 200
    data = response.json()
    assert all(not locker["isOccupied"] for locker in data)
