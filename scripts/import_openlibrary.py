import argparse
import json
from pathlib import Path
import time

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
    try:
        response = requests.get(
            SEARCH_URL,
            params={"title": title, "author": "Arthur Conan Doyle", "limit": 1},
            timeout=20,
        )
        response.raise_for_status()
    except requests.RequestException as error:
        print(f"Request failed for '{title}': {error}")
        return None

    data = response.json()
    docs = data.get("docs", [])

    if not docs:
        return None

    return docs[0]


def build_source_url(work):
    key = work.get("key", "")

    if not key:
        return OPEN_LIBRARY_URL

    if key.startswith("/"):
        return OPEN_LIBRARY_URL + key

    return f"{OPEN_LIBRARY_URL}/works/{key}"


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
        "original_title": title,
        "type": "imported",
        "keywords": subjects[:8],
        "keywords_en": subjects[:8],
        "clues": [],
        "clues_en": [],
        "characters": ["Arthur Conan Doyle"],
        "characters_en": ["Arthur Conan Doyle"],
        "summary": summary,
        "summary_ru": summary,
        "summary_en": summary,
        "source": "Open Library",
        "source_url": build_source_url(work),
    }

def add_case(case):
    cases = load_cases()

    existing_ids = {item["id"] for item in cases}

    if case["id"] in existing_ids:
        return False

    cases.append(case)
    save_cases(cases)

    return True

def import_title(title):
    work = fetch_work_by_title(title)

    if work is None:
        print(f"No work found: {title}")
        return False

    case = build_case_from_work(work)
    added = add_case(case)

    if added:
        print(f"Added: {case['title']}")
        return True

    print(f"Already exists: {case['title']}")
    return False

def import_titles_from_file(path):
    titles_path = Path(path)

    with open(titles_path, "r", encoding="utf-8") as file:
        titles = [
            line.strip()
            for line in file
            if line.strip()
        ]

    added_count = 0

    for title in titles:
        if import_title(title):
            added_count += 1

        time.sleep(1)

    print(f"Imported {added_count} new cases.")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("title", nargs="?", help="Sherlock Holmes story title")
    parser.add_argument("--file", help="Path to file with titles")
    args = parser.parse_args()

    if args.file:
        import_titles_from_file(args.file)
        return

    if args.title:
        import_title(args.title)
        return

    print("Provide a title or use --file.")

if __name__ == "__main__":
    main()