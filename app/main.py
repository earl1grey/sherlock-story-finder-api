from app.cases import load_cases
from app.matcher import find_matches


def print_matches(matches):
    print("\nPossible matches:")

    for index, match in enumerate(matches, start=1):
        clues = ", ".join(match["matched_words"]) or "none"
        vibes = ", ".join(match.get("vibes", []))

        if vibes:
            print(f"   Vibes: {vibes}")

        print(
            f"{index}. {match['display_title']} — "
            f"similarity: {match['similarity']}%"
        )
        print(f"   Clues: {clues}")
        print(f"   Explanation: {match['explanation']}")
        print(f"   Summary: {match['summary']}")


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