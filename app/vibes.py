VIBE_ALIASES = {
    "жуткий": "creepy",
    "жуткие": "creepy",
    "страшный": "creepy",
    "страшные": "creepy",
    "мрачный": "dark",
    "мрачные": "dark",
    "готика": "gothic",
    "готический": "gothic",
    "уютный": "cozy",
    "уютные": "cozy",
    "рождественский": "christmas",
    "рождество": "christmas",
    "приключение": "adventure",
    "приключения": "adventure",
    "трагичный": "tragic",
    "трагичные": "tragic",
    "шифр": "cipher",
    "головоломка": "puzzle",
}


def normalize_vibe(vibe):
    normalized = vibe.lower().strip()

    return VIBE_ALIASES.get(normalized, normalized)


def get_all_vibes(cases):
    vibes = set()

    for case in cases:
        vibes.update(case.get("vibes", []))

    return sorted(vibes)


def filter_cases_by_vibe(cases, vibe):
    normalized_vibe = normalize_vibe(vibe)

    filtered_cases = []

    for case in cases:
        case_vibes = [
            current_vibe.lower()
            for current_vibe in case.get("vibes", [])
        ]

        if normalized_vibe in case_vibes:
            filtered_cases.append(case)

    return filtered_cases