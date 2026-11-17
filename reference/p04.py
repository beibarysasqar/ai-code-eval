def merge_stock(a: dict[str, int], b: dict[str, int]) -> dict[str, int]:
    total = dict(a)
    for item, qty in b.items():
        total[item] = total.get(item, 0) + qty
    return {item: qty for item, qty in total.items() if qty > 0}
