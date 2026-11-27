def first_most_common(s: str) -> str | None:
    counts: dict[str, int] = {}
    for ch in s:
        if not ch.isspace():
            counts[ch] = counts.get(ch, 0) + 1

    if not counts:
        return None

    return max(counts.items(), key=lambda item: item[1])[0]