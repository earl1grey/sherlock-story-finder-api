from app.cases import load_cases


def test_load_cases():
    cases = load_cases()

    assert len(cases) > 0
    assert "title" in cases[0]
    assert "summary" in cases[0]
    assert "keywords" in cases[0]