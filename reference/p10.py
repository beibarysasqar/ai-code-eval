def first_most_common(s: str) -> str | None:
    counts = {}
    for ch in s:
        if not ch.isspace():
            counts[ch] = counts.get(ch, 0) + 1
    if not counts:
        return None
    # dicts keep insertion order, so on a tie max() returns the earliest char
    return max(counts, key=counts.get)
