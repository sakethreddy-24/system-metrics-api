import pytest
from app.main import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_root(client):
    res = client.get("/")
    assert res.status_code == 200
    data = res.get_json()
    assert "service" in data
    assert data["service"] == "system-metrics-api"


def test_health(client):
    res = client.get("/health")
    assert res.status_code in [200, 503]
    data = res.get_json()
    assert "status" in data
    assert data["status"] in ["healthy", "degraded"]


def test_metrics_all(client):
    res = client.get("/metrics")
    assert res.status_code == 200
    data = res.get_json()
    assert "cpu" in data
    assert "memory" in data
    assert "disk" in data
    assert "timestamp" in data


def test_metrics_cpu(client):
    res = client.get("/metrics/cpu")
    assert res.status_code == 200
    data = res.get_json()
    assert "cpu" in data
    assert "usage_percent" in data["cpu"]


def test_metrics_memory(client):
    res = client.get("/metrics/memory")
    assert res.status_code == 200
    data = res.get_json()
    assert "memory" in data
    assert "usage_percent" in data["memory"]


def test_metrics_disk(client):
    res = client.get("/metrics/disk")
    assert res.status_code == 200
    data = res.get_json()
    assert "disk" in data
    assert "partitions" in data["disk"]


def test_system_info(client):
    res = client.get("/info")
    assert res.status_code == 200
    data = res.get_json()
    assert "hostname" in data
    assert "app_version" in data
