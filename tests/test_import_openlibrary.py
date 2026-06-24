from pathlib import Path

from scripts.import_openlibrary import (
    build_case_from_work,
    import_titles_from_file,
    normalize_id,
)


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


def test_import_titles_file_can_be_read(tmp_path, monkeypatch):
    titles_file = tmp_path / "titles.txt"
    titles_file.write_text("A Study in Scarlet\n", encoding="utf-8")

    imported_titles = []

    def fake_import_title(title):
        imported_titles.append(title)
        return True

    monkeypatch.setattr(
        "scripts.import_openlibrary.import_title",
        fake_import_title,
    )

    import_titles_from_file(Path(titles_file))

    assert imported_titles == ["A Study in Scarlet"]