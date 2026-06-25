from app.external_sources import merge_cases


def test_merge_cases_keeps_local_and_external_cases():
    local_cases = [
        {
            "id": "speckled_band",
            "title": "Пёстрая лента",
            "original_title": "The Adventure of the Speckled Band",
        }
    ]

    external_cases = [
        {
            "id": "openlibrary_gloria_scott",
            "title": "The Gloria Scott",
            "original_title": "The Gloria Scott",
        }
    ]

    result = merge_cases(local_cases, external_cases)

    assert len(result) == 2
    assert result[0]["id"] == "speckled_band"
    assert result[1]["id"] == "openlibrary_gloria_scott"


def test_merge_cases_removes_duplicate_ids():
    local_cases = [
        {
            "id": "same_id",
            "title": "Local Case",
            "original_title": "Local Case",
        }
    ]

    external_cases = [
        {
            "id": "same_id",
            "title": "External Case",
            "original_title": "External Case",
        }
    ]

    result = merge_cases(local_cases, external_cases)

    assert len(result) == 1
    assert result[0]["title"] == "Local Case"