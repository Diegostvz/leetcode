"""
LeetCode 53 - Maximum Subarray (Medium)

Problem:
    Given an integer array nums, find the contiguous subarray (containing
    at least one number) with the largest sum, and return its sum.

Key idea (where does the subarray END?):
    For each index i, the best sum of a subarray ending EXACTLY at i is
    either nums[i] alone (start fresh) or nums[i] added to the best
    subarray ending at i - 1 (extend it):

        best_ending_here[i] = max(nums[i], best_ending_here[i - 1] + nums[i])

    If what you carry is negative, it only hurts -> start again at i.
    The answer is the maximum of best_ending_here over all i.

Approach 1 - DP array

    Store best_ending_here for every index, then take its max.

    Complexity:
        Time:  O(n)
        Space: O(n) -> the best_ending_here array.

Approach 2 - Kadane's algorithm (two variables)

    Each value only depends on the previous one, so keep just two numbers:
    the best sum ending here and the best sum seen so far.

    Complexity:
        Time:  O(n) -> single pass. O(n) is optimal: every element must be
               read, any unread one could change the answer.
        Space: O(1)

    Note:
        - Two pointers that shrink the ends do not work: a greedy cut
          cannot be undone and a negative in the middle can be worth
          keeping ([5, -1, 5] -> 9, the whole array).
        - Initialise with nums[0], NOT 0: the subarray cannot be empty, so
          with all negatives ([-3, -1, -2]) the answer is -1, not 0.
        - Index -1 trap: with best_ending_here[i - 1] at i = 0, Python reads
          the LAST element instead of failing. Handle i = 0 explicitly.
        - Follow-up (divide and conquer) is O(n log n): worse than Kadane.
"""


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        """Approach 2 - Kadane's algorithm, O(1) space (submitted solution)."""
        best_ending_here = nums[0]  # best sum of a subarray ending at i
        answer = nums[0]  # best sum seen so far

        for x in nums[1:]:
            best_ending_here = max(x, best_ending_here + x)  # start fresh | extend
            answer = max(answer, best_ending_here)

        return answer

    def max_sub_array_dp(self, nums: list[int]) -> int:
        """Approach 1 - DP array, O(n) space."""
        n = len(nums)
        best_ending_here = [0] * n
        best_ending_here[0] = nums[0]  # i = 0 handled explicitly (no index -1)

        for i in range(1, n):
            best_ending_here[i] = max(nums[i], best_ending_here[i - 1] + nums[i])

        return max(best_ending_here)


def brute_force(nums: list[int]) -> int:
    """O(n^2) reference: try every subarray (only used in the tests)."""
    return max(
        sum(nums[i : j + 1]) for i in range(len(nums)) for j in range(i, len(nums))
    )


if __name__ == "__main__":
    import random

    sol = Solution()

    cases = (
        ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),  # LeetCode example 1
        ([1], 1),  # LeetCode example 2
        ([5, 4, -1, 7, 8], 23),  # LeetCode example 3: whole array
        ([-3, -1, -2], -1),  # all negative: cannot return 0
        ([-5], -5),
        ([5, -1, 5], 9),  # keeping a negative in the middle pays off
        ([2, -10, 3], 3),  # start fresh after a big negative
        ([0, 0, 0], 0),
        ([0, 0], 0),
    )

    for nums, expected in cases:
        assert sol.maxSubArray(nums) == expected, f"kadane: {nums}"
        assert sol.max_sub_array_dp(nums) == expected, f"dp: {nums}"

    # Random check against brute force
    for _ in range(500):
        nums = [random.randint(-10, 10) for _ in range(random.randint(1, 15))]
        expected = brute_force(nums)
        assert sol.maxSubArray(nums) == expected, f"kadane: {nums}"
        assert sol.max_sub_array_dp(nums) == expected, f"dp: {nums}"

    print("OK")
