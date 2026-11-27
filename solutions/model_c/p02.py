
def chunk(items: list, size: int) -> list[list]:
    if size <= 0:
        raise ValueError

    return [items[i:i + size] for i in range(0, len(items), size)]
