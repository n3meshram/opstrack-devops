
import pytest
from app.app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json["application"] == "OpsTrack"


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "UP"


def test_create_incident(client):
    response = client.post(
        "/incidents",
        json={"title": "Application deployment failed"}
    )

    assert response.status_code == 201
    assert response.json["title"] == "Application deployment failed"


def test_incident_without_title(client):
    response = client.post("/incidents", json={})
    assert response.status_code == 400
