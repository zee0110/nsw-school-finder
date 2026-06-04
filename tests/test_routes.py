"""Tests for the Flask routes and JSON API."""


def test_index_loads(client):
    resp = client.get("/")
    assert resp.status_code == 200
    assert b"NSW School Finder" in resp.data


def test_index_search_filters(client):
    resp = client.get("/?sector=Catholic")
    assert resp.status_code == 200
    assert b"Catholic" in resp.data


def test_detail_page(client):
    resp = client.get("/school/1001")
    assert resp.status_code == 200
    assert b"Parramatta Public School" in resp.data


def test_detail_404(client):
    resp = client.get("/school/99999")
    assert resp.status_code == 404
    assert b"not found" in resp.data.lower()


def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"


def test_api_schools_json(client):
    resp = client.get("/api/schools?sector=Government")
    assert resp.status_code == 200
    body = resp.get_json()
    assert "total" in body
    assert all(s["sector"] == "Government" for s in body["schools"])


def test_api_search_by_query(client):
    resp = client.get("/api/schools?q=newcastle")
    body = resp.get_json()
    assert body["total"] >= 1
