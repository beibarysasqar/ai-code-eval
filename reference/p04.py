def moving_average(nums: list[float], k: int) -> list[float]:
    if k <= 0:
        raise ValueError("k must be positive")
    if k > len(nums):
        return []
    # keep a running window sum so the large input is not O(n * k)
    window = sum(nums[:k])
    result = [window / k]
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]
        result.append(window / k)
    return result
