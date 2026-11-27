from itertools import accumulate


def moving_average(nums: list[float], k: int) -> list[float]:
    if k <= 0:
        raise ValueError("k must be positive")
    n = len(nums)
    if k > n:
        return []
    prefix = list(accumulate(nums, initial=0.0))
    return [(prefix[i + k] - prefix[i]) / k for i in range(n - k + 1)]