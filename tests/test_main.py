from app.main import get_preferred_explanation, get_preferred_summary


def test_get_preferred_explanation_uses_english():
    match = {
        "explanation_ru": "Совпали улики: змея.",
        "explanation_en": "Matched clues: snake.",
    }

    assert get_preferred_explanation(match) == "Matched clues: snake."


def test_get_preferred_explanation_falls_back_to_russian():
    match = {
        "explanation_ru": "Совпали улики: змея.",
    }

    assert get_preferred_explanation(match) == "Совпали улики: змея."


def test_get_preferred_summary_uses_english():
    match = {
        "summary_ru": "Русское описание.",
        "summary_en": "English summary.",
    }

    assert get_preferred_summary(match) == "English summary."


def test_get_preferred_summary_falls_back_to_russian():
    match = {
        "summary_ru": "Русское описание.",
    }

    assert get_preferred_summary(match) == "Русское описание."