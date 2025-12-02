# tests/test_main.py
from pathlib import Path

from fastapi.testclient import TestClient
from src.main import api

client = TestClient(api)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"msg": "Hello, Bloq.it!!!"}

def test_path():
    path = Path(__file__)
    x = 5