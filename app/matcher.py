import re


def normalize_text(text):
    return text.lower()


def split_words(text):
    return re.findall(r"[а-яёa-z0-9]+", normalize_text(text))


def get_case_words(case):
    words = set()

    for keyword in case["keywords"]:
        words.update(split_words(keyword))

    words.update(split_words(case["summary"]))

    return words


def calculate_confidence(score, best_score):
    if best_score == 0:
        return 0

    return round(score / best_score * 100)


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
                }
            )

    scored_results.sort(key=lambda item: item["score"], reverse=True)

    if not scored_results:
        return []

    best_score = scored_results[0]["score"]

    for result in scored_results:
        result["confidence"] = calculate_confidence(result["score"], best_score)

    return scored_results[:limit]