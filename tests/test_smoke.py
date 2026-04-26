from fastapi.testclient import TestClient

from api.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200


def test_index_smoke():
    r = client.post("/index", json={"country": "KEN"})
    assert r.status_code == 200
    body = r.json()
    assert 0 <= body["composite"] <= 1
    assert "sub_indices" in body
    assert "disclaimer" in body


def test_data_generator_deterministic():
    from digital_inclusion.data import make_records
    a, ta, ya = make_records(seed=1)
    b, tb, yb = make_records(seed=1)
    assert (a.head(50) == b.head(50)).all().all()
    assert ta == tb and ya == yb
