
from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to E-commerce API"
    }


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_products():
    response = client.get("/products")

    assert response.status_code == 200

    data = response.json()

    assert len(data["products"]) == 3
    assert data["products"][0]["name"] == "Laptop"
