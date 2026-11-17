def run_lengths(items: list) -> list[tuple]:
    result = []
    for item in items:
        if result and result[-1][0] == item:
            value, count = result[-1]
            result[-1] = (value, count + 1)
        else:
            result.append((item, 1))
    return result
