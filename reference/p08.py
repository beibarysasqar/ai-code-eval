def group_by_initial(words: list[str]) -> dict[str, list[str]]:
    groups = {}
    for word in words:
        if word == "":
            continue
        groups.setdefault(word[0].lower(), []).append(word)
    return groups
