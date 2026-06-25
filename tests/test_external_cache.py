from app.external_cache import (
    build_cache_key,
    get_cached_cases,
    normalize_cache_key,
    set_cached_cases,
)


def test_normalize_cache_key():
    assert normalize_cache_key("  Snake   Whistle Night  ") == "snake whistle night"


def test_build_cache_key():
    key = build_cache_key(
        source="openlibrary",
        query="Snake Whistle",
        limit=10,
    )

    assert key == "openlibrary:10:snake whistle"


def test_set_and_get_cached_cases(tmp_path):
    cache_path = tmp_path / "external_cache.json"

    cases = [
        {
            "id": "openlibrary_test",
            "title": "Test Case",
        }
    ]

    set_cached_cases(
        source="openlibrary",
        query="test query",
        limit=10,
        cases=cases,
        cache_path=cache_path,
    )

    result = get_cached_cases(
        source="openlibrary",
        query="test query",
        limit=10,
        cache_path=cache_path,
    )

    assert result == cases


def test_get_cached_cases_returns_none_for_missing_entry(tmp_path):
    cache_path = tmp_path / "external_cache.json"

    result = get_cached_cases(
        source="openlibrary",
        query="unknown query",
        limit=10,
        cache_path=cache_path,
    )

    assert result is None