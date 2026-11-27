def second_largest(nums: list[int]) -> int | None:
    largest = None
    second = None

    for num in nums:
        if largest is None or num > largest:
            if num != largest:
                second = largest
                largest = num
        elif num != largest and (second is None or num > second):
            second = num

    return second