import json
from pathlib import Path


CACHE_PATH = Path(__file__).resolve().parent.parent / "data" / "external_cache.json"


def normalize_cache_key(text):
    return " ".join(text.lower().strip().split())


def build_cache_key(source, query, limit):
    normalized_query = normalize_cache_key(query)

    return f"{source}:{limit}:{normalized_query}"


def load_cache(cache_path=CACHE_PATH):
    if not cache_path.exists():
        return {}

    with open(cache_path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_cache(cache, cache_path=CACHE_PATH):
    cache_path.parent.mkdir(parents=True, exist_ok=True)

    with open(cache_path, "w", encoding="utf-8") as file:
        json.dump(cache, file, ensure_ascii=False, indent=2)


def get_cached_cases(source, query, limit, cache_path=CACHE_PATH):
    cache = load_cache(cache_path)
    key = build_cache_key(source, query, limit)

    entry = cache.get(key)

    if entry is None:
        return None

    return entry["cases"]


def set_cached_cases(source, query, limit, cases, cache_path=CACHE_PATH):
    cache = load_cache(cache_path)
    key = build_cache_key(source, query, limit)

    cache[key] = {
        "source": source,
        "query": query,
        "limit": limit,
        "cases": cases,
    }

    save_cache(cache, cache_path)