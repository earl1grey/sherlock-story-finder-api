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

    matches = find_matches("snake whistle night", cases)

    assert len(matches) > 0
    assert "explanation" in matches[0]
    assert matches[0]["explanation"].startswith("Matched clues")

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

def test_match_has_english_explanation_only():
    cases = load_cases()

    matches = find_matches("snake whistle night", cases)

    assert len(matches) > 0
    assert matches[0]["explanation"] == "Matched clues: night, snake, whistle."
    assert "explanation_ru" not in matches[0]
    assert "explanation_en" not in matches[0]

def test_match_has_english_summary():
    cases = load_cases()

    matches = find_matches("snake whistle night", cases)

    assert len(matches) > 0
    assert matches[0]["summary"] == (
        "A case about a mysterious death, a whistle at night, "
        "and a hidden danger inside a room."
    )
    assert "summary_ru" not in matches[0]
    assert "summary_en" not in matches[0]

def test_find_creepy_vibe_matches_expected_cases():
    cases = load_cases()

    matches = find_matches("creepy scary gothic", cases, limit=5)
    titles = {match["title"] for match in matches}

    assert "Собака Баскервилей" in titles
    assert "Пёстрая лента" in titles


def test_find_creepy_vibe_in_russian():
    cases = load_cases()

    matches = find_matches("жуткие страшные рассказы", cases, limit=5)
    titles = {match["title"] for match in matches}

    assert "Собака Баскервилей" in titles
    assert "Пёстрая лента" in titles


def test_match_result_has_vibes():
    cases = load_cases()

    matches = find_matches("creepy gothic moor", cases)

    assert len(matches) > 0
    assert "vibes" in matches[0]
    assert "creepy" in matches[0]["vibes"]