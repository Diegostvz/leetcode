"""
LeetCode 41 - First Missing Positive (Hard)

Problem:
    Given an unsorted integer array nums, return the smallest positive
    integer that is not present in nums. Must run in O(n) time and use
    O(1) auxiliary space.

Approach 1 - Cyclic sort (use the array itself as a hash set)

    Key observation: with n elements, the answer is always in [1, n + 1].
    - If nums contains exactly 1..n, the answer is n + 1.
    - Otherwise, the answer is the first missing value in 1..n.
    So values <= 0 or > n are irrelevant, and the n positions of the
    array are enough to record which of 1..n appear: value v goes to
    index v - 1.
    1. For each i, while nums[i] is in [1, n] and is not already in its
       place (nums[nums[i] - 1] != nums[i]), swap it into index
       nums[i] - 1.
    2. Scan again: the first i with nums[i] != i + 1 gives i + 1.
       If every position is correct, return n + 1.

    Complexity:
        Time:  O(n) -> each swap places one value in its final position,
               so there are at most n swaps in total, despite the while
               inside the for.
        Space: O(1) -> the input array is modified in-place.

    Note:
        - A single variable cannot work: you must remember WHICH values
          appeared, and that needs O(n) information -> store it in nums.
        - Stop condition compares nums[nums[i] - 1] with nums[i], not
          with i + 1: otherwise duplicates ([1, 1]) loop forever.
        - Python tuple swap trap: in
              nums[i], nums[nums[i] - 1] = nums[nums[i] - 1], nums[i]
          the left side is assigned left to right, so nums[nums[i] - 1]
          uses the NEW nums[i]. Compute j = nums[i] - 1 before swapping.
        - The input array is modified (allowed by the problem).
"""


class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:

        n = len(nums)

        # 1. Place every value v in [1, n] at index v - 1
        for i in range(n):
            while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
                j = nums[i] - 1  # target index, computed BEFORE swapping
                nums[i], nums[j] = nums[j], nums[i]

        # 2. First position holding the wrong value -> missing positive
        for i, elem in enumerate(nums):
            if elem != i + 1:
                return i + 1
        return n + 1  # nums contains exactly 1..n


if __name__ == "__main__":
    sol = Solution()

    cases = (
        ([1, 2, 0], 3),
        ([3, 4, -1, 1], 2),
        ([7, 8, 9, 11, 12], 1),  # all values out of range
        ([1, 1], 2),  # duplicates: must not loop forever
        ([1], 2),
        ([2], 1),
        ([5, 4, 3, 2, 1], 6),  # permutation of 1..n -> n + 1
        ([-5, 0, -1], 1),  # no positives
    )

    for nums, expected in cases:
        assert sol.firstMissingPositive(nums.copy()) == expected, f"{nums}"

    print("OK")
