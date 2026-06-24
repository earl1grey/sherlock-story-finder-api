from app.cases import get_case_by_id, load_cases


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