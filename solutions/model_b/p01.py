def second_largest(nums: list[int]) -> int | None:
    unique = set(nums)
    if len(unique) < 2:
        return None
    return sorted(unique, reverse=True)[1]