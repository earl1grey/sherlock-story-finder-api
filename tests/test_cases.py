from app.cases import get_case_by_id, get_display_title, load_cases, with_display_title


def test_load_cases():
    cases = load_cases()

    assert len(cases) > 0
    assert "title" in cases[0]
    assert "summary" in cases[0]
    assert "keywords" in cases[0]

def test_get_case_by_id():
    case = get_case_by_id("speckled_band")

    assert case is not None
    assert case["title"] == "Пёстрая лента"


def test_get_case_by_unknown_id():
    case = get_case_by_id("unknown_case")

    assert case is None

def test_get_display_title():
    case = get_case_by_id("speckled_band")

    display_title = get_display_title(case)

    assert display_title == "Пёстрая лента (The Adventure of the Speckled Band)"


def test_with_display_title():
    case = get_case_by_id("hound_of_baskervilles")

    result = with_display_title(case)

    assert result["display_title"] == "Собака Баскервилей (The Hound of the Baskervilles)"
    assert result["title"] == "Собака Баскервилей"
    assert result["original_title"] == "The Hound of the Baskervilles"