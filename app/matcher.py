import re


STOP_WORDS = {
    "там", "тут", "где", "это", "этот", "эта", "эти",
    "был", "была", "было", "были", "будет",
    "и", "а", "но", "или",
    "в", "во", "на", "с", "со", "по", "про", "из", "за", "у", "к", "о", "об",
    "дело", "рассказ", "история", "книга", "повесть",
    "какой", "какая", "какое", "который", "которая", "которые",
}


def normalize_text(text):
    return text.lower().replace("ё", "е")


def split_words(text):
    words = re.findall(r"[а-яеa-z0-9]+", normalize_text(text))

    return [
        word
        for word in words
        if word not in STOP_WORDS
    ]


def get_case_words(case):
    words = set()

    searchable_fields = [
        "id",
        "title",
        "original_title",
        "summary",
    ]

    searchable_lists = [
        "keywords",
        "clues",
        "characters",
    ]

    for field in searchable_fields:
        value = case.get(field)

        if value:
            words.update(split_words(value))

    for field in searchable_lists:
        for item in case.get(field, []):
            words.update(split_words(item))

    return words


def calculate_similarity(score, best_score):
    if best_score == 0:
        return 0

    return round(score / best_score * 100)

def build_explanation(matched_words):
    if not matched_words:
        return "Совпавших улик не найдено."

    clues = ", ".join(matched_words)

    return f"Совпали улики: {clues}."

def find_matches(query, cases, limit=3):
    query_words = set(split_words(query))
    scored_results = []

    for case in cases:
        case_words = get_case_words(case)
        matched_words = sorted(query_words & case_words)
        score = len(matched_words)

        if score > 0:
            scored_results.append(
                {
                    "title": case["title"],
                    "score": score,
                    "matched_words": matched_words,
                    "summary": case["summary"],
                    "explanation": build_explanation(matched_words),
                }
            )

    scored_results.sort(key=lambda item: item["score"], reverse=True)

    if not scored_results:
        return []

    best_score = scored_results[0]["score"]

    for result in scored_results:
        result["similarity"] = calculate_similarity(result["score"], best_score)

    return scored_results[:limit]