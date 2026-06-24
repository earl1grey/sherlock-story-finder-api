from app.cases import load_cases


def main():
    cases = load_cases()

    print("Sherlock Story Finder")
    print("Available cases:")

    for case in cases:
        print(f"- {case['title']}")


if __name__ == "__main__":
    main()