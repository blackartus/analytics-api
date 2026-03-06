from app.app import app


def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200


def test_add_data():
    client = app.test_client()
    response = client.post("/data", json={"key": "value"})
    assert response.status_code == 201
    assert response.get_json() == {"received": {"key": "value"}}

