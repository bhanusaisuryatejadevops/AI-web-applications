from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "healthy"

def test_infer():
    r = client.post("/infer", json={"text":"hello world"})
    assert r.status_code == 200
    assert r.json()["status"] == "ok"
    assert "result" in r.json()
