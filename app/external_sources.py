import requests

from app.external_cache import get_cached_cases, set_cached_cases
from scripts.import_openlibrary import build_case_from_work


OPEN_LIBRARY_SEARCH_URL = "https://openlibrary.org/search.json"


def search_openlibrary_cases(query, limit=10, use_cache=True):
    if not query.strip():
        return []

    if use_cache:
        cached_cases = get_cached_cases(
            source="openlibrary",
            query=query,
            limit=limit,
        )

        if cached_cases is not None:
            return cached_cases

    try:
        response = requests.get(
            OPEN_LIBRARY_SEARCH_URL,
            params={
                "q": f"{query} sherlock holmes",
                "author": "Arthur Conan Doyle",
                "limit": limit,
                "fields": "key,title,author_name,first_publish_year,subject",
            },
            timeout=20,
        )
        response.raise_for_status()
    except requests.RequestException as error:
        print(f"Open Library search failed: {error}")
        return []

    data = response.json()
    docs = data.get("docs", [])

    cases = []

    for work in docs:
        case = build_case_from_work(work)

        case["id"] = f"openlibrary_{case['id']}"
        case["source"] = "Open Library"
        case["source_type"] = "external"

        cases.append(case)

    if use_cache:
        set_cached_cases(
            source="openlibrary",
            query=query,
            limit=limit,
            cases=cases,
        )

    return cases


def merge_cases(local_cases, external_cases):
    merged_cases = []
    seen_ids = set()
    seen_titles = set()

    for case in local_cases + external_cases:
        case_id = case.get("id")
        title = case.get("title", "").lower()
        original_title = case.get("original_title", "")
        normalized_title = f"{title}|{original_title}".lower()

        if case_id in seen_ids:
            continue

        if normalized_title in seen_titles:
            continue

        seen_ids.add(case_id)
        seen_titles.add(normalized_title)
        merged_cases.append(case)

    return merged_cases