from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_and_list_flags():
    flag = {"key": "new-dashboard", "enabled": True}
    create_resp = client.post("/api/v1/flags", json=flag)
    assert create_resp.status_code == 200
    data = create_resp.json()
    assert data["key"] == flag["key"]
    assert data["enabled"] is True

    list_resp = client.get("/api/v1/flags")
    assert list_resp.status_code == 200
    flags = list_resp.json()
    assert any(f["key"] == "new-dashboard" for f in flags)
