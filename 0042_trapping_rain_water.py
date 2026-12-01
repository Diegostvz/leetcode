"""
LeetCode 42 - Trapping Rain Water (Hard)

Problem:
    Given n non-negative integers representing an elevation map where the
    width of each bar is 1, compute how much water it can trap after
    raining.

Key idea (column by column):
    The water above column i rises up to the lower of the two highest
    walls around it:

        water[i] = min(max_left[i], max_right[i]) - height[i]

    max_left[i]  = highest bar in height[0..i]
    max_right[i] = highest bar in height[i..n-1]
    Never negative, since both maxima include height[i] itself.

Approach 1 - Prefix / suffix maxima

    1. max_left: scan left to right, max_left[i] = max(max_left[i-1], h[i]).
    2. max_right: scan right to left, max_right[i] = max(max_right[i+1], h[i]).
    3. Sum min(max_left[i], max_right[i]) - height[i] over all i.

    Complexity:
        Time:  O(n) -> three linear passes.
        Space: O(n) -> two auxiliary arrays.

Approach 2 - Two pointers

    Keep lo / hi pointers at both ends and the running maxima left_max /
    right_max. At each step move the side with the LOWER wall:
    - If left_max < right_max, the water at lo is limited by left_max
      (there is a higher wall somewhere on the right, so the right side
      can't be the bottleneck): add left_max - height[lo], move lo right.
    - Otherwise do the symmetric thing on hi and move it left.
    Updating left_max / right_max before adding water keeps the amount
    non-negative.

    Complexity:
        Time:  O(n) -> each index is visited once.
        Space: O(1) -> only four variables.

    Note:
        - Thinking hole by hole (matching walls of equal height) breaks on
          nested pools and when the right wall is lower ([5, 0, 3] -> 3).
          Think column by column instead.
        - Recomputing max(height[:i + 1]) for each i is O(n^2): reuse the
          previous maximum.
        - Two pointers: the side with the lower max is the bottleneck, so
          its water is already known without seeing the rest.
        - Empty input -> 0.
"""


class Solution:
    def trap(self, height: list[int]) -> int:
        """Approach 2 - Two pointers, O(1) space (submitted solution)."""
        lo, hi = 0, len(height) - 1
        left_max = right_max = 0
        water = 0

        while lo < hi:
            left_max = max(left_max, height[lo])
            right_max = max(right_max, height[hi])
            if left_max < right_max:
                water += left_max - height[lo]  # left wall is the bottleneck
                lo += 1
            else:
                water += right_max - height[hi]  # right wall is the bottleneck
                hi -= 1

        return water

    def trap_prefix_max(self, height: list[int]) -> int:
        """Approach 1 - Prefix / suffix maxima, O(n) space."""
        if not height:
            return 0

        n = len(height)

        max_left = [0] * n
        max_left[0] = height[0]
        for i in range(1, n):
            max_left[i] = max(max_left[i - 1], height[i])

        max_right = [0] * n
        max_right[n - 1] = height[n - 1]
        for i in range(n - 2, -1, -1):
            max_right[i] = max(max_right[i + 1], height[i])

        return sum(min(max_left[i], max_right[i]) - height[i] for i in range(n))


if __name__ == "__main__":
    sol = Solution()

    cases = (
        ([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 6),  # LeetCode example 1
        ([4, 2, 0, 3, 2, 5], 9),  # LeetCode example 2 (nested pools)
        ([5, 0, 3], 3),  # right wall lower than left
        ([], 0),  # empty
        ([3], 0),  # single bar
        ([1, 2, 3, 4], 0),  # increasing: nothing trapped
        ([4, 3, 2, 1], 0),  # decreasing: nothing trapped
        ([2, 0, 2], 2),
        ([3, 0, 0, 2, 0, 4], 10),
    )

    for height, expected in cases:
        assert sol.trap(height) == expected, f"two pointers: {height}"
        assert sol.trap_prefix_max(height) == expected, f"prefix max: {height}"

    print("OK")
