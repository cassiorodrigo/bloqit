import pytest
from fastapi.testclient import TestClient

from fastapi import FastAPI

from src.routers.bloq import bloq_router

test_app = FastAPI()
test_app.include_router(bloq_router)

client = TestClient(test_app)

def test_get_all_bloqs():
    response = client.get("/bloqs/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    # If you know the expected contents or schema, add more assertions here

def test_get_bloq_by_id():
    known_id = "22ffa3c5-3a3d-4f71-81f1-cac18ffbc510"  # Replace with a valid ID for test
    response = client.get(f"/bloqs/{known_id}")
    assert response.status_code == 200
    data = response.json()
    # Validate that the data matches expected Bloq schema
    assert "id" in data and data["id"] == known_id

    # Test for unknown id handling, expecting 404
    unknown_id = "nonexistent-id"
    response = client.get(f"/bloqs/{unknown_id}")
    assert response.status_code == 404
