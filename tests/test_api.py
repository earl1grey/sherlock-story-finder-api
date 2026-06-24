from fastapi.testclient import TestClient

from app.api import app


client = TestClient(app)


def test_root():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Sherlock Story Finder API is running"


def test_match_case():
    response = client.post(
        "/match",
        json={"query": "там была змея и свист ночью"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["query"] == "там была змея и свист ночью"
    assert len(data["matches"]) > 0
    assert data["matches"][0]["title"] == "Пёстрая лента"


def test_get_cases():
    response = client.get("/cases")

    assert response.status_code == 200

    data = response.json()

    assert data["count"] > 0
    assert len(data["cases"]) == data["count"]
    assert "title" in data["cases"][0]
    assert "summary" in data["cases"][0]