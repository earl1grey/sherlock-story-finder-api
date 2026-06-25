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

def test_import_openlibrary_case(monkeypatch):
    fake_work = {
        "title": "A Study in Scarlet",
        "first_publish_year": 1887,
        "subject": ["Sherlock Holmes", "Detective fiction"],
        "key": "/works/OL123W",
    }

    def fake_fetch_work_by_title(title):
        return fake_work

    def fake_add_case(case):
        return True

    monkeypatch.setattr(
        "app.api.fetch_work_by_title",
        fake_fetch_work_by_title,
    )
    monkeypatch.setattr(
        "app.api.add_case",
        fake_add_case,
    )

    response = client.post(
        "/import/openlibrary",
        json={"title": "A Study in Scarlet"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["imported"] is True
    assert data["case"]["title"] == "A Study in Scarlet"

def test_get_case_by_id():
    response = client.get("/cases/speckled_band")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == "speckled_band"
    assert data["title"] == "Пёстрая лента"


def test_get_case_by_unknown_id():
    response = client.get("/cases/unknown_case")

    assert response.status_code == 404
    assert response.json()["detail"] == "Case not found"

def test_match_case_with_limit():
    response = client.post(
        "/match?limit=1",
        json={"query": "змея свист ночью собака болото"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["limit"] == 1
    assert len(data["matches"]) == 1

def test_match_case_with_invalid_limit():
    response = client.post(
        "/match?limit=0",
        json={"query": "змея свист ночью"},
    )

    assert response.status_code == 422

def test_get_cases_has_display_title():
    response = client.get("/cases")

    assert response.status_code == 200

    data = response.json()

    assert "display_title" in data["cases"][0]


def test_get_case_by_id_has_display_title():
    response = client.get("/cases/speckled_band")

    assert response.status_code == 200

    data = response.json()

    assert data["display_title"] == "Пёстрая лента (The Adventure of the Speckled Band)"

def test_match_case_returns_clean_english_output():
    response = client.post(
        "/match",
        json={"query": "snake whistle night"},
    )

    assert response.status_code == 200

    data = response.json()
    match = data["matches"][0]

    assert "explanation" in match
    assert "summary" in match

    assert "explanation_ru" not in match
    assert "explanation_en" not in match
    assert "summary_ru" not in match
    assert "summary_en" not in match

    assert match["explanation"].startswith("Matched clues")
    assert match["summary"].startswith("A case about")

def test_match_case_with_external_sources(monkeypatch):
    def fake_search_openlibrary_cases(query, limit=10, use_cache=True):
        return [
            {
                "id": "openlibrary_gloria_scott",
                "title": "The Gloria Scott",
                "original_title": "The Gloria Scott",
                "display_title": "The Gloria Scott",
                "type": "imported",
                "keywords": ["gloria", "scott", "ship"],
                "keywords_en": ["gloria", "scott", "ship"],
                "clues": [],
                "clues_en": [],
                "characters": ["Arthur Conan Doyle"],
                "characters_en": ["Arthur Conan Doyle"],
                "summary": "External source summary.",
                "source": "Open Library",
                "source_type": "external",
                "source_url": "https://openlibrary.org/works/example",
            }
        ]

    monkeypatch.setattr(
        "app.api.search_openlibrary_cases",
        fake_search_openlibrary_cases,
    )

    response = client.post(
        "/match?source=all",
        json={"query": "gloria scott ship"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["source"] == "all"
    assert data["include_external"] is True
    assert data["external_count"] == 1

def test_match_case_returns_clean_english_output():
    response = client.post(
        "/match",
        json={"query": "snake whistle night"},
    )

    assert response.status_code == 200

    data = response.json()
    match = data["matches"][0]

    assert "explanation" in match
    assert "summary" in match
    assert "explanation_ru" not in match
    assert "explanation_en" not in match
    assert "summary_ru" not in match
    assert "summary_en" not in match

def test_match_case_uses_local_source_by_default():
    response = client.post(
        "/match",
        json={"query": "snake whistle night"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["source"] == "local"
    assert data["include_external"] is False
    assert data["external_count"] == 0
    assert len(data["matches"]) > 0


def test_match_case_with_external_source_only(monkeypatch):
    def fake_search_openlibrary_cases(query, limit=10, use_cache=True):
        return [
            {
                "id": "openlibrary_gloria_scott",
                "title": "The Gloria Scott",
                "original_title": "The Gloria Scott",
                "type": "imported",
                "keywords": ["gloria", "scott", "ship"],
                "keywords_en": ["gloria", "scott", "ship"],
                "clues": [],
                "clues_en": [],
                "characters": ["Arthur Conan Doyle"],
                "characters_en": ["Arthur Conan Doyle"],
                "summary": "External source summary.",
                "summary_en": "External source summary.",
                "source": "Open Library",
                "source_type": "external",
                "source_url": "https://openlibrary.org/works/example",
            }
        ]

    monkeypatch.setattr(
        "app.api.search_openlibrary_cases",
        fake_search_openlibrary_cases,
    )

    response = client.post(
        "/match?source=external",
        json={"query": "gloria scott ship"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["source"] == "external"
    assert data["include_external"] is True
    assert data["external_count"] == 1
    assert len(data["matches"]) > 0
    assert data["matches"][0]["id"] == "openlibrary_gloria_scott"
    assert data["matches"][0]["source"] == "Open Library"


def test_match_case_rejects_invalid_source():
    response = client.post(
        "/match?source=unknown",
        json={"query": "snake whistle night"},
    )

    assert response.status_code == 422


def test_match_case_keeps_include_external_backward_compatibility(monkeypatch):
    def fake_search_openlibrary_cases(query, limit=10, use_cache=True):
        return [
            {
                "id": "openlibrary_test_case",
                "title": "External Test Case",
                "original_title": "External Test Case",
                "type": "imported",
                "keywords": ["external", "test"],
                "keywords_en": ["external", "test"],
                "clues": [],
                "clues_en": [],
                "characters": [],
                "characters_en": [],
                "summary": "External test summary.",
                "summary_en": "External test summary.",
                "source": "Open Library",
                "source_type": "external",
                "source_url": "https://openlibrary.org/works/example",
            }
        ]

    monkeypatch.setattr(
        "app.api.search_openlibrary_cases",
        fake_search_openlibrary_cases,
    )

    response = client.post(
        "/match?include_external=true",
        json={"query": "external test"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["source"] == "all"
    assert data["include_external"] is True
    assert data["external_count"] == 1

def test_get_vibes():
    response = client.get("/vibes")

    assert response.status_code == 200

    data = response.json()

    assert "creepy" in data["vibes"]


def test_match_case_with_vibe_filter():
    response = client.post(
        "/match?vibe=creepy&limit=5",
        json={"query": "scary gothic mystery"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["vibe"] == "creepy"
    assert len(data["matches"]) > 0

    for match in data["matches"]:
        assert "creepy" in match["vibes"]


def test_match_case_with_russian_vibe_filter():
    response = client.post(
        "/match",
        params={"vibe": "жуткие", "limit": 5},
        json={"query": "страшные жуткие рассказы"},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["vibe"] == "creepy"
    assert len(data["matches"]) > 0