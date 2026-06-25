from app.cases import load_cases
from app.matcher import find_matches


def get_preferred_explanation(match):
    return (
        match.get("explanation_en")
        or match.get("explanation")
        or match.get("explanation_ru")
        or "No explanation available."
    )


def get_preferred_summary(match):
    return (
        match.get("summary_en")
        or match.get("summary")
        or match.get("summary_ru")
        or "No summary available."
    )


def print_matches(matches):
    print("\nPossible matches:")

    for index, match in enumerate(matches, start=1):
        clues = ", ".join(match["matched_words"]) or "none"

        print(
            f"{index}. {match['display_title']} — "
            f"similarity: {match['similarity']}%"
        )
        print(f"   Clues: {clues}")
        print(f"   Explanation: {get_preferred_explanation(match)}")
        print(f"   Summary: {get_preferred_summary(match)}")


def main():
    cases = load_cases()

    print("Sherlock Story Finder")
    query = input("Describe a Sherlock Holmes case: ")

    matches = find_matches(query, cases)

    if not matches:
        print("No matches found.")
        return

    print_matches(matches)


if __name__ == "__main__":
    main()