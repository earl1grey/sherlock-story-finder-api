import json
from pathlib import Path


DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "cases.json"


def load_cases():
    with open(DATA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)

def get_case_by_id(case_id):
    cases = load_cases()

    for case in cases:
        if case["id"] == case_id:
            return case

    return None