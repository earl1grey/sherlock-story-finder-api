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


def get_display_title(case):
    title = case["title"]
    original_title = case.get("original_title")

    if original_title:
        return f"{title} ({original_title})"

    return title


def with_display_title(case):
    return {
        **case,
        "display_title": get_display_title(case),
    }


def with_display_titles(cases):
    return [
        with_display_title(case)
        for case in cases
    ]