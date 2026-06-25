import json
from pathlib import Path


DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "cases.json"


VIBE_DATA = {
    "hound_of_baskervilles": {
        "vibes": ["creepy", "gothic", "dark", "mystery"],
        "vibe_keywords": [
            "creepy", "scary", "dark", "gothic", "curse", "moor", "hound",
            "жуткий", "жуткие", "страшный", "страшные", "мрачный", "мрачные",
            "готический", "проклятие", "болото"
        ],
    },
    "speckled_band": {
        "vibes": ["creepy", "dangerous", "mystery"],
        "vibe_keywords": [
            "creepy", "scary", "dangerous", "snake", "night", "whistle",
            "жуткий", "жуткие", "страшный", "страшные", "опасный",
            "змея", "ночь", "свист"
        ],
    },
    "copper_beeches": {
        "vibes": ["creepy", "gothic", "domestic mystery"],
        "vibe_keywords": [
            "creepy", "gothic", "estate", "governess", "prisoner",
            "жуткий", "жуткие", "готический", "усадьба", "гувернантка", "пленница"
        ],
    },
    "blue_carbuncle": {
        "vibes": ["cozy", "christmas", "light"],
        "vibe_keywords": [
            "cozy", "christmas", "holiday", "light", "fun",
            "уютный", "рождество", "праздник", "легкий", "забавный"
        ],
    },
    "red_headed_league": {
        "vibes": ["clever", "comic", "heist"],
        "vibe_keywords": [
            "clever", "funny", "comic", "heist", "bank",
            "умный", "забавный", "комичный", "ограбление", "банк"
        ],
    },
    "scandal_in_bohemia": {
        "vibes": ["clever", "society", "romantic"],
        "vibe_keywords": [
            "clever", "society", "romantic", "irene", "adler", "king",
            "умный", "светский", "романтика", "ирен", "адлер", "король"
        ],
    },
    "dancing_men": {
        "vibes": ["cipher", "tragic", "mysterious"],
        "vibe_keywords": [
            "cipher", "code", "secret", "tragic", "mysterious",
            "шифр", "код", "тайна", "трагичный", "загадочный"
        ],
    },
    "six_napoleons": {
        "vibes": ["puzzle", "detective", "jewel"],
        "vibe_keywords": [
            "puzzle", "detective", "jewel", "statue", "bust", "pearl",
            "головоломка", "детектив", "драгоценность", "статуя", "бюст", "жемчужина"
        ],
    },
    "final_problem": {
        "vibes": ["dark", "dramatic", "rivalry"],
        "vibe_keywords": [
            "dark", "dramatic", "moriarty", "waterfall", "death", "rivalry",
            "мрачный", "драматичный", "мориарти", "водопад", "смерть", "противостояние"
        ],
    },
    "empty_house": {
        "vibes": ["return", "revenge", "sniper"],
        "vibe_keywords": [
            "return", "revenge", "sniper", "moran", "trap",
            "возвращение", "месть", "снайпер", "моран", "ловушка"
        ],
    },
    "study_in_scarlet": {
        "vibes": ["origin", "revenge", "dark"],
        "vibe_keywords": [
            "origin", "revenge", "murder", "dark", "first case",
            "начало", "месть", "убийство", "мрачный", "первое дело"
        ],
    },
    "sign_of_four": {
        "vibes": ["adventure", "treasure", "chase"],
        "vibe_keywords": [
            "adventure", "treasure", "chase", "india", "boat",
            "приключение", "сокровище", "погоня", "индия", "лодка"
        ],
    },
}


def load_cases():
    with open(DATA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def save_cases(cases):
    with open(DATA_PATH, "w", encoding="utf-8") as file:
        json.dump(cases, file, ensure_ascii=False, indent=2)


def add_vibes_to_cases(cases):
    updated_cases = []
    updated_count = 0

    for case in cases:
        updated_case = dict(case)
        case_id = updated_case.get("id")
        vibe_data = VIBE_DATA.get(case_id)

        if vibe_data:
            updated_case.update(vibe_data)
            updated_count += 1

        updated_cases.append(updated_case)

    return updated_cases, updated_count


def enrich_vibes():
    cases = load_cases()
    updated_cases, updated_count = add_vibes_to_cases(cases)

    save_cases(updated_cases)

    return updated_count


def main():
    updated_count = enrich_vibes()

    print(f"Updated cases with vibes: {updated_count}")


if __name__ == "__main__":
    main()