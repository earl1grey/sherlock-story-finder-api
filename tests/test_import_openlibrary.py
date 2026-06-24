from scripts.import_openlibrary import build_case_from_work, normalize_id


def test_normalize_id():
    assert normalize_id("A Study in Scarlet") == "a_study_in_scarlet"


def test_build_case_from_work():
    work = {
        "title": "A Study in Scarlet",
        "first_publish_year": 1887,
        "subject": ["Sherlock Holmes", "Detective fiction"],
        "key": "/works/OL123W",
    }

    case = build_case_from_work(work)

    assert case["id"] == "a_study_in_scarlet"
    assert case["title"] == "A Study in Scarlet"
    assert case["source"] == "Open Library"
    assert "Sherlock Holmes" in case["keywords"]