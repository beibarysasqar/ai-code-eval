
def first_most_common(s: str) -> str | None:
    counts = {}
    first = {}

    for i, ch in enumerate(s):
        if ch.isspace():
            continue
        counts[ch] = counts.get(ch, 0) + 1
        if ch not in first:
            first[ch] = i

    if not counts:
        return None

    return max(counts, key=lambda ch: counts[ch])
