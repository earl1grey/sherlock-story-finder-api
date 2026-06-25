from app.cases import load_cases
from app.matcher import find_matches


def print_matches(matches):
    print("\nВозможные совпадения:")

    for index, match in enumerate(matches, start=1):
        clues = ", ".join(match["matched_words"])

        print(f"{index}. {match['display_title']} — похожесть: {match['similarity']}%")
        print(f"   Улики: {clues}")
        print(f"   Дедукция: {match['explanation']}")
        print(f"   {match['summary']}")


def main():
    cases = load_cases()

    print("Sherlock Story Finder")
    query = input("Опишите дело Холмса: ")

    matches = find_matches(query, cases)

    if not matches:
        print("Совпадений не найдено.")
        return

    print_matches(matches)


if __name__ == "__main__":
    main()