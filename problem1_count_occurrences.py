from typing import List


def count_occurrences_linear(nums: List[int], target: int) -> int:
    """Count how many times target appears in nums using a linear scan.

    Time: O(n), Space: O(1).
    """
    if not nums:  # empty array
        return 0

    count = 0
    for value in nums:
        if value == target:
            count += 1
    return count


def find_first_occurrence(nums: List[int], target: int) -> int:
    """Return the index of the first occurrence of target, or -1 if absent."""
    low, high = 0, len(nums) - 1
    result = -1
    while low <= high:
        mid = low + (high - low) // 2
        if nums[mid] == target:
            result = mid
            high = mid - 1          # keep looking left for earlier occurrences
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return result


def find_last_occurrence(nums: List[int], target: int) -> int:
    """Return the index of the last occurrence of target, or -1 if absent."""
    low, high = 0, len(nums) - 1
    result = -1
    while low <= high:
        mid = low + (high - low) // 2
        if nums[mid] == target:
            result = mid
            low = mid + 1           # keep looking right for later occurrences
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return result


def count_occurrences_binary(nums: List[int], target: int) -> int:
    """Count occurrences of target in a sorted array using binary search.

    Finds the first and last index of target; count = last - first + 1.
    Time: O(log n), Space: O(1).
    """
    if not nums:  # empty array
        return 0

    first = find_first_occurrence(nums, target)
    if first == -1:  # target not in array
        return 0

    last = find_last_occurrence(nums, target)
    return last - first + 1


if __name__ == "__main__":
    tests = [
        ([1, 2, 2, 2, 3, 4, 5], 2, 3),
        ([1, 1, 1, 1, 1], 1, 5),
        ([1, 3, 5, 7, 9], 2, 0),
        ([], 4, 0),
        ([7], 7, 1),
        ([7], 3, 0),
        ([1, 2, 3], 1, 1),
        ([1, 2, 3], 3, 1),
    ]
    for nums, target, expected in tests:
        lin = count_occurrences_linear(nums, target)
        bin_ = count_occurrences_binary(nums, target)
        status = "OK" if lin == bin_ == expected else "FAIL"
        print(f"{status}: nums={nums}, target={target} -> linear={lin}, binary={bin_}, expected={expected}")