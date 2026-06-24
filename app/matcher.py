import re


def normalize_text(text):
    return text.lower()


def split_words(text):
    return re.findall(r"[а-яёa-z0-9]+", normalize_text(text))


def find_matches(query, cases, limit=3):
    query_words = set(split_words(query))
    results = []

    for case in cases:
        case_words = set()

        for keyword in case["keywords"]:
            case_words.update(split_words(keyword))

        case_words.update(split_words(case["summary"]))
        matched_words = sorted(query_words & case_words)

        score = len(matched_words)

        if score > 0:
            results.append(
                {
                    "title": case["title"],
                    "score": score,
                    "matched_words": matched_words,
                    "summary": case["summary"],
                }
            )

    results.sort(key=lambda item: item["score"], reverse=True)

    return results[:limit]