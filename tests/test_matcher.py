from app.cases import load_cases
from app.matcher import build_explanation, build_explanation_en, find_matches, split_words


def test_split_words():
    words = split_words("Змея, свист ночью!")

    assert words == ["змея", "свист", "ночью"]


def test_split_words_removes_stop_words():
    words = split_words("там была история про змею")

    assert words == ["змею"]


def test_find_match_by_keyword():
    cases = load_cases()

    matches = find_matches("дело где была змея и свист ночью", cases)

    assert len(matches) > 0
    assert matches[0]["title"] == "Пёстрая лента"
    assert "змея" in matches[0]["matched_words"]
    assert "свист" in matches[0]["matched_words"]


def test_find_match_for_baskervilles():
    cases = load_cases()

    matches = find_matches("собака на болотах и проклятие семьи", cases)

    assert len(matches) > 0
    assert matches[0]["title"] == "Собака Баскервилей"


def test_match_has_similarity():
    cases = load_cases()

    matches = find_matches("змея свист ночью", cases)

    assert len(matches) > 0
    assert "similarity" in matches[0]
    assert matches[0]["similarity"] == 100

def test_build_explanation():
    explanation = build_explanation(["змея", "свист"])

    assert explanation == "Совпали улики: змея, свист."


def test_match_has_explanation():
    cases = load_cases()

    matches = find_matches("змея свист ночью", cases)

    assert len(matches) > 0
    assert "explanation" in matches[0]
    assert matches[0]["explanation"].startswith("Совпали улики")

def test_find_match_by_clue_field():
    cases = load_cases()

    matches = find_matches("шифр пляшущие человечки", cases)

    assert len(matches) > 0
    assert matches[0]["title"] == "Пляшущие человечки"


def test_find_match_by_character_field():
    cases = load_cases()

    matches = find_matches("дело где был Мориарти и водопад", cases)

    assert len(matches) > 0
    assert matches[0]["title"] == "Последнее дело Холмса"

def test_find_match_in_english():
    cases = load_cases()

    matches = find_matches("there was a snake and a whistle at night", cases)

    assert len(matches) > 0
    assert matches[0]["title"] == "Пёстрая лента"


def test_find_baskervilles_in_english():
    cases = load_cases()

    matches = find_matches("hound on the moor and family curse", cases)

    assert len(matches) > 0
    assert matches[0]["title"] == "Собака Баскервилей"


def test_find_match_by_original_english_title():
    cases = load_cases()

    matches = find_matches("The Red-Headed League", cases)

    assert len(matches) > 0
    assert matches[0]["title"] == "Союз рыжих"

def test_match_has_display_title():
    cases = load_cases()

    matches = find_matches("snake whistle night", cases)

    assert len(matches) > 0
    assert matches[0]["display_title"] == "Пёстрая лента (The Adventure of the Speckled Band)"

def test_build_explanation_en():
    explanation = build_explanation_en(["snake", "whistle"])

    assert explanation == "Matched clues: snake, whistle."


def test_match_has_bilingual_explanations():
    cases = load_cases()

    matches = find_matches("snake whistle night", cases)

    assert len(matches) > 0
    assert "explanation_ru" in matches[0]
    assert "explanation_en" in matches[0]
    assert matches[0]["explanation_ru"].startswith("Совпали улики")
    assert matches[0]["explanation_en"].startswith("Matched clues")

def test_match_has_bilingual_summaries():
    cases = load_cases()

    matches = find_matches("snake whistle night", cases)

    assert len(matches) > 0
    assert "summary_ru" in matches[0]
    assert "summary_en" in matches[0]
    assert matches[0]["summary_ru"] == "Дело о загадочной смерти девушки, ночном свисте и опасности, скрытой в комнате."
    assert matches[0]["summary_en"] == "A case about a mysterious death, a whistle at night, and a hidden danger inside a room."