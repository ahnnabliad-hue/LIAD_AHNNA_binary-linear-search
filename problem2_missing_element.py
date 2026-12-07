from typing import List


def _missing_when_no_gap(nums: List[int]) -> int:
    """Handle an array with no gap inside it (missing value is at an end).

    The array alone cannot say which end, so we follow the activity's examples:
    [1, 2, 3, 4, 5] -> 6 (missing at the end)
    [2, 3, 4, 5, 6] -> 1 (missing at the beginning, sequence assumed to start at 1)
    """
    if nums[0] > 1:
        return nums[0] - 1
    return nums[-1] + 1


def find_missing_linear(nums: List[int]) -> int:
    """Find the missing integer using a linear scan.

    At index i the expected value is nums[0] + i. The first index where this
    fails shows the missing value. Time: O(n), Space: O(1).
    """
    if len(nums) < 2:
        raise ValueError("nums must contain at least 2 elements")

    for i in range(len(nums)):
        if nums[i] != nums[0] + i:
            return nums[0] + i

    return _missing_when_no_gap(nums)


def find_missing_binary(nums: List[int]) -> int:
    """Find the missing integer using binary search.

    Binary search for the first index where nums[mid] != nums[0] + mid.
    Everything before the gap matches the expected value; everything after
    it is shifted by one. Time: O(log n), Space: O(1).
    """
    if len(nums) < 2:
        raise ValueError("nums must contain at least 2 elements")

    low, high = 0, len(nums) - 1
    first_mismatch = -1
    while low <= high:
        mid = low + (high - low) // 2
        if nums[mid] != nums[0] + mid:
            first_mismatch = mid    # possible gap here, check the left half
            high = mid - 1
        else:
            low = mid + 1           # still matching, gap is to the right

    if first_mismatch == -1:        # no gap found inside the array
        return _missing_when_no_gap(nums)

    return nums[0] + first_mismatch


if __name__ == "__main__":
    tests = [
        ([1, 2, 3, 4, 6], 5),
        ([2, 3, 4, 5, 6], 1),
        ([1, 2, 3, 4, 5], 6),
        ([1, 3], 2),
        ([-3, -2, -1, 1, 2], 0),
        ([-5, -4, -2], -3),
        ([1000000000 - 3, 1000000000 - 2, 1000000000], 1000000000 - 1),
        ([10, 11, 12, 14, 15, 16], 13),
    ]
    for nums, expected in tests:
        lin = find_missing_linear(nums)
        bin_ = find_missing_binary(nums)
        status = "OK" if lin == bin_ == expected else "FAIL"
        print(f"{status}: nums={nums} -> linear={lin}, binary={bin_}, expected={expected}")