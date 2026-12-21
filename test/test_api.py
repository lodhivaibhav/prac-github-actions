from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "message": "v1"}


def test_time_endpoints():
    assert "time" in client.get("/time").json()
    assert "date" in client.get("/date").json()
    assert "day" in client.get("/day").json()


def test_calculator_add():
    response = client.post("/calculator/add", json={"a": 2, "b": 3})
    assert response.status_code == 200
    assert response.json()["result"] == 5


def test_calculator_divide_by_zero():
    response = client.post("/calculator/divide", json={"a": 1, "b": 0})
    assert response.status_code == 400


def test_openapi_spec_lists_endpoints():
    spec = client.get("/openapi.json").json()
    assert spec["openapi"].startswith("3.")
    assert "/calculator/add" in spec["paths"]
    assert "/time" in spec["paths"]
