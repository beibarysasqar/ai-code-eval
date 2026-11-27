def first_most_common(s: str) -> str | None:
    count = {}
    first = {}
    for i, c in enumerate(s):
        if not c.isspace():
            if c not in count:
                count[c] = 0
                first[c] = i
            count[c] += 1
    if not count:
        return None
    max_count = max(count.values())
    candidates = [c for c, cnt in count.items() if cnt == max_count]
    return min(candidates, key=lambda c: first[c])