def moving_average(nums: list[float], k: int) -> list[float]:
    if k <= 0:
        raise ValueError
    n = len(nums)
    if k > n:
        return []
    result = []
    window_sum = sum(nums[:k])
    result.append(window_sum / k)
    for i in range(k, n):
        window_sum += nums[i] - nums[i - k]
        result.append(window_sum / k)
    return result