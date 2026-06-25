from app.cases import load_cases
from app.matcher import find_matches


def print_matches(matches):
    print("\nВозможные совпадения / Possible matches:")

    for index, match in enumerate(matches, start=1):
        clues = ", ".join(match["matched_words"])

        print(
            f"{index}. {match['display_title']} — "
            f"похожесть / similarity: {match['similarity']}%"
        )
        print(f"   Улики / Clues: {clues}")
        print(f"   Дедукция / Deduction: {match['explanation_ru']}")
        print(f"   {match['explanation_en']}")
        print("   Описание / Summary:")
        print(f"   RU: {match['summary_ru']}")

        if match.get("summary_en"):
            print(f"   EN: {match['summary_en']}")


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