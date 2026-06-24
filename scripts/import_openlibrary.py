import argparse
import json
from pathlib import Path

import requests


DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "cases.json"
SEARCH_URL = "https://openlibrary.org/search.json"
OPEN_LIBRARY_URL = "https://openlibrary.org"


def load_cases():
    with open(DATA_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def save_cases(cases):
    with open(DATA_PATH, "w", encoding="utf-8") as file:
        json.dump(cases, file, ensure_ascii=False, indent=2)


def normalize_id(text):
    return (
        text.lower()
        .replace(" ", "_")
        .replace("'", "")
        .replace(",", "")
        .replace(".", "")
    )


def fetch_work_by_title(title):
    response = requests.get(
        SEARCH_URL,
        params={"title": title, "author": "Arthur Conan Doyle", "limit": 1},
        timeout=10,
    )
    response.raise_for_status()

    data = response.json()
    docs = data.get("docs", [])

    if not docs:
        return None

    return docs[0]


def build_case_from_work(work):
    title = work.get("title", "Unknown title")
    subjects = work.get("subject", [])[:10]

    summary_parts = []

    if work.get("first_publish_year"):
        summary_parts.append(f"First published in {work['first_publish_year']}.")

    if subjects:
        summary_parts.append("Subjects: " + ", ".join(subjects[:5]) + ".")

    summary = " ".join(summary_parts) or "No summary available."

    return {
        "id": normalize_id(title),
        "title": title,
        "type": "imported",
        "keywords": subjects[:8],
        "summary": summary,
        "source": "Open Library",
        "source_url": OPEN_LIBRARY_URL + work.get("key", ""),
    }


def add_case(case):
    cases = load_cases()

    existing_ids = {item["id"] for item in cases}

    if case["id"] in existing_ids:
        return False

    cases.append(case)
    save_cases(cases)

    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("title", help="Sherlock Holmes story title")
    args = parser.parse_args()

    work = fetch_work_by_title(args.title)

    if work is None:
        print("No work found.")
        return

    case = build_case_from_work(work)
    added = add_case(case)

    if added:
        print(f"Added: {case['title']}")
    else:
        print(f"Already exists: {case['title']}")


if __name__ == "__main__":
    main()