import json
from pathlib import Path


DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "cases.json"


ENGLISH_DATA = {
    "red_headed_league": {
        "keywords_en": ["red-headed", "league", "bank", "job", "copying", "cellar", "tunnel"],
        "clues_en": ["strange job", "red hair", "copying encyclopedia", "tunnel to the bank"],
        "characters_en": ["Sherlock Holmes", "Doctor Watson", "Jabez Wilson"],
        "summary_en": "A case about a strange organization for red-haired men that hides a plan to rob a bank.",
    },
    "speckled_band": {
        "keywords_en": ["snake", "whistle", "night", "stepfather", "room", "safe"],
        "clues_en": ["night whistle", "speckled band", "mysterious death", "danger in the room"],
        "characters_en": ["Sherlock Holmes", "Doctor Watson", "Helen Stoner", "Doctor Roylott"],
        "summary_en": "A case about a mysterious death, a whistle at night, and a hidden danger inside a room.",
    },
    "hound_of_baskervilles": {
        "keywords_en": ["hound", "dog", "moor", "Baskerville", "inheritance", "curse"],
        "clues_en": ["glowing hound", "family curse", "tracks on the moor", "fear of the heir"],
        "characters_en": ["Sherlock Holmes", "Doctor Watson", "Henry Baskerville", "Stapleton"],
        "summary_en": "A case about the Baskerville family curse and a mysterious hound on the moor.",
    },
    "study_in_scarlet": {
        "keywords_en": ["revenge", "murder", "ring", "writing", "America", "Mormons"],
        "clues_en": ["the word RACHE", "wedding ring", "pills", "past in America"],
        "characters_en": ["Sherlock Holmes", "Doctor Watson", "Jefferson Hope"],
        "summary_en": "The first Holmes and Watson case about a mysterious murder, revenge, and clues leading into the past.",
    },
    "sign_of_four": {
        "keywords_en": ["treasure", "India", "four", "pearls", "boat", "chase"],
        "clues_en": ["treasure map", "mysterious pearls", "chase on the Thames", "Indian past"],
        "characters_en": ["Sherlock Holmes", "Doctor Watson", "Mary Morstan", "Jonathan Small"],
        "summary_en": "A case about a missing father, Indian treasure, a secret pact, and the sign of four.",
    },
    "scandal_in_bohemia": {
        "keywords_en": ["photograph", "king", "Bohemia", "Irene", "Adler", "blackmail"],
        "clues_en": ["compromising photograph", "disguise", "fire alarm", "Irene Adler"],
        "characters_en": ["Sherlock Holmes", "Doctor Watson", "Irene Adler", "King of Bohemia"],
        "summary_en": "A case about the King of Bohemia, a compromising photograph, and the woman who outsmarted Holmes.",
    },
    "blue_carbuncle": {
        "keywords_en": ["goose", "stone", "carbuncle", "Christmas", "hat", "jewel"],
        "clues_en": ["lost hat", "Christmas goose", "precious stone", "blue carbuncle"],
        "characters_en": ["Sherlock Holmes", "Doctor Watson", "Henry Baker"],
        "summary_en": "A Christmas case about a lost hat, a goose, and the precious blue carbuncle.",
    },
    "dancing_men": {
        "keywords_en": ["cipher", "dancing men", "drawings", "code", "letter", "secret"],
        "clues_en": ["strange drawings", "dancing men", "coded messages", "threat from the past"],
        "characters_en": ["Sherlock Holmes", "Doctor Watson", "Hilton Cubitt"],
        "summary_en": "A case about a strange cipher made of dancing men and a secret from a woman's past.",
    },
    "six_napoleons": {
        "keywords_en": ["Napoleon", "bust", "statue", "pearl", "broken", "theft"],
        "clues_en": ["broken busts", "identical statues", "black pearl", "strange attacks"],
        "characters_en": ["Sherlock Holmes", "Doctor Watson", "Lestrade"],
        "summary_en": "A case about several broken busts of Napoleon and a hidden search for a precious jewel.",
    },
    "final_problem": {
        "keywords_en": ["Moriarty", "waterfall", "Reichenbach", "professor", "death", "struggle"],
        "clues_en": ["Professor Moriarty", "Reichenbach Falls", "final confrontation", "Holmes's note"],
        "characters_en": ["Sherlock Holmes", "Doctor Watson", "Professor Moriarty"],
        "summary_en": "A case about the confrontation between Holmes and Professor Moriarty at the Reichenbach Falls.",
    },
    "empty_house": {
        "keywords_en": ["return", "Holmes", "empty house", "sniper", "dummy", "Moran"],
        "clues_en": ["Holmes returns", "wax bust", "shot from the empty house", "Colonel Moran"],
        "characters_en": ["Sherlock Holmes", "Doctor Watson", "Colonel Moran"],
        "summary_en": "A case about Holmes returning after Reichenbach and setting a trap for a dangerous marksman.",
    },
    "copper_beeches": {
        "keywords_en": ["governess", "hair", "estate", "beeches", "prisoner", "window"],
        "clues_en": ["strange governess job", "short cut hair", "forbidden room", "prisoner in the house"],
        "characters_en": ["Sherlock Holmes", "Doctor Watson", "Violet Hunter"],
        "summary_en": "A case about a governess, strange working conditions, and a secret hidden inside a house.",
    },
}


def load_cases():
    with open(DATA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def save_cases(cases):
    with open(DATA_PATH, "w", encoding="utf-8") as file:
        json.dump(cases, file, ensure_ascii=False, indent=2)


def enrich_cases():
    cases = load_cases()
    updated_count = 0

    for case in cases:
        case_id = case.get("id")

        if case_id not in ENGLISH_DATA:
            continue

        case.update(ENGLISH_DATA[case_id])
        updated_count += 1

    save_cases(cases)

    return updated_count


def main():
    updated_count = enrich_cases()

    print(f"Updated cases: {updated_count}")


if __name__ == "__main__":
    main()