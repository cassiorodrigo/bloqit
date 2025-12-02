import pytest
from fastapi.testclient import TestClient
from fastapi import FastAPI
from unittest.mock import patch, MagicMock

from src.load_joson import generate_all_of_entity, load_fake_db
from src.routers.rents import rents_router
from src.types_support import RentSize, RentStatus, Bloq

app = FastAPI()
app.include_router(rents_router)

client = TestClient(app)


@pytest.fixture
def rent_request_data():
    return {
        "address": "101 Av. des Champs-Élysées, 75008 Paris, France",
        "weight": 10,
        "size": "M"
    }


def test_get_all_rents():
    response = client.get("/rents/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


def test_create_new_rent_success(rent_request_data):

    response = client.post("/rents/create", json=rent_request_data)
    assert response.status_code == 201
    data = response.json()
    assert data["lockerId"] == "8b4b59ae-8de5-4322-a426-79c29315a9f1"
    assert data["status"] == RentStatus.CREATED.value
    assert data["size"] == RentSize[rent_request_data["size"]].value



def test_get_rent_by_invalid_id():

    response = client.get("/rents/rent-1")
    assert response.status_code == 422


def test_get_rent_by_valid_id():
    response = client.get("/rents/40efc6fd-f10c-4561-88bf-be916613377c")
    assert response.status_code == 200
