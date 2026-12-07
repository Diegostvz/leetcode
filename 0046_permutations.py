"""
LeetCode 46 - Permutations (Medium)

Problem:
    Given an array nums of distinct integers, return all the possible
    permutations. The answer may be returned in any order.

Approach 1 - Backtracking with a used array

    Build one permutation at a time and save it when it is complete:
    1. len(permutation) == n -> save a COPY.
    2. For every index i not used yet: choose (mark used + append
       nums[i]), explore (recurse), undo (unmark + pop()).
    The tree has n options at the first level, n - 1 at the second, ...
    -> n! leaves, one per permutation.

    Complexity:
        Time:  O(n * n!) -> n! permutations, O(n) to copy each one.
        Space: O(n) -> recursion depth + used + current permutation
               (output list not counted).

    Note:
        - Same template as LeetCode 39 / 40: choose -> explore -> undo.
        - 39 vs 46: in combinations the order does not matter, so a start
          index prevents going back; in permutations the order matters,
          so the loop always starts at 0 and skips the used elements.
        - Append the VALUE nums[i], not the index i.
        - Undo with pop() (removes the last one), NOT pop(i) (removes the
          element at position i of the permutation).
        - itertools.permutations returns tuples: convert to lists before
          comparing in the tests ([1, 2] != (1, 2)).
"""

import itertools


class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        permutations = []
        permutation = []
        used = [False] * len(nums)

        def backtrack() -> None:
            if len(permutation) == len(nums):
                permutations.append(permutation.copy())
                return

            for i in range(len(nums)):
                if used[i]:
                    continue  # already in the permutation
                used[i] = True  # choose
                permutation.append(nums[i])
                backtrack()  # explore
                used[i] = False  # undo
                permutation.pop()

        backtrack()
        return permutations


if __name__ == "__main__":
    sol = Solution()

    assert sorted(sol.permute([1, 2, 3])) == [
        [1, 2, 3],
        [1, 3, 2],
        [2, 1, 3],
        [2, 3, 1],
        [3, 1, 2],
        [3, 2, 1],
    ]
    assert sorted(sol.permute([0, 1])) == [[0, 1], [1, 0]]
    assert sorted(sol.permute([1])) == [[1]]

    # Reference: itertools (only allowed in the tests)
    for nums in ([1, 2, 3, 4], [5, -1, 0, 7, 3]):
        expected = [list(p) for p in itertools.permutations(nums)]
        assert sorted(sol.permute(nums)) == sorted(expected), f"{nums}"

    print("OK")
