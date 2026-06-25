from app.main import print_matches


def test_print_matches_outputs_clean_english_text(capsys):
    matches = [
        {
            "display_title": "Пёстрая лента (The Adventure of the Speckled Band)",
            "similarity": 100,
            "matched_words": ["night", "snake", "whistle"],
            "explanation": "Matched clues: night, snake, whistle.",
            "summary": (
                "A case about a mysterious death, a whistle at night, "
                "and a hidden danger inside a room."
            ),
        }
    ]

    print_matches(matches)

    output = capsys.readouterr().out

    assert "Possible matches:" in output
    assert "Пёстрая лента (The Adventure of the Speckled Band)" in output
    assert "similarity: 100%" in output
    assert "Clues: night, snake, whistle" in output
    assert "Explanation: Matched clues: night, snake, whistle." in output
    assert "Summary: A case about a mysterious death" in output
    assert "Дедукция" not in output
    assert "Описание" not in output