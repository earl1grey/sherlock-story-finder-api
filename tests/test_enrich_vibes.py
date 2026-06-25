from scripts.enrich_vibes import VIBE_DATA, add_vibes_to_cases


def test_vibe_data_contains_creepy_cases():
    assert "hound_of_baskervilles" in VIBE_DATA
    assert "speckled_band" in VIBE_DATA
    assert "creepy" in VIBE_DATA["hound_of_baskervilles"]["vibes"]


def test_add_vibes_to_cases():
    cases = [
        {
            "id": "hound_of_baskervilles",
            "title": "Собака Баскервилей",
        }
    ]

    updated_cases, updated_count = add_vibes_to_cases(cases)

    assert updated_count == 1
    assert updated_cases[0]["vibes"]
    assert "creepy" in updated_cases[0]["vibes"]