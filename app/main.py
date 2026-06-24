from app.cases import load_cases
from app.matcher import find_matches


def main():
    cases = load_cases()

    print("Sherlock Story Finder")
    query = input("Опишите дело Холмса: ")

    matches = find_matches(query, cases)

    if not matches:
        print("Совпадений не найдено.")
        return

    print("\nВозможные совпадения:")

    for index, match in enumerate(matches, start=1):
        print(f"{index}. {match['title']} — score: {match['score']}")
        print(f"   Улики: {', '.join(match['matched_words'])}")
        print(f"   {match['summary']}")


if __name__ == "__main__":
    main()