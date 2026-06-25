from app.cases import load_cases
from app.vibes import filter_cases_by_vibe, get_all_vibes, normalize_vibe


def test_normalize_vibe():
    assert normalize_vibe("жуткие") == "creepy"
    assert normalize_vibe("creepy") == "creepy"


def test_get_all_vibes():
    cases = load_cases()

    vibes = get_all_vibes(cases)

    assert "creepy" in vibes


def test_filter_cases_by_vibe():
    cases = load_cases()

    filtered_cases = filter_cases_by_vibe(cases, "creepy")
    titles = {case["title"] for case in filtered_cases}

    assert "Собака Баскервилей" in titles
    assert "Пёстрая лента" in titles


def test_filter_cases_by_russian_vibe_alias():
    cases = load_cases()

    filtered_cases = filter_cases_by_vibe(cases, "жуткие")
    titles = {case["title"] for case in filtered_cases}

    assert "Собака Баскервилей" in titles
    assert "Пёстрая лента" in titles