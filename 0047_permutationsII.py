"""
LeetCode 47 - Permutations II (Medium)

Problem:
    Given a collection of numbers nums that might contain duplicates,
    return all possible UNIQUE permutations in any order.

Approach 1 - Backtracking + skip duplicates at the same level

    Same as LeetCode 46 (used array, choose -> explore -> undo), plus:
    1. Sort nums so equal values are next to each other.
    2. In the loop, skip nums[i] if it is already used (as in 46), or if
       it equals nums[i - 1] and nums[i - 1] is NOT used.
    Why "not used[i - 1]": with [1, 1', 2]
    - 1 not used -> we are at the same level where 1 was already tried;
      picking 1' now would repeat the same permutations -> skip.
    - 1 used -> 1 is already placed higher up in the permutation, so
      placing 1' next is legitimate ([1, 1', 2]) -> do not skip.
    This way equal values are always used in their sorted order, and
    each unique permutation is generated exactly once.

    Complexity:
        Time:  O(n * n!) -> worst case all distinct (same as 46); with
               duplicates only the unique permutations are generated.
        Space: O(n) -> recursion depth + used + current permutation
               (output list not counted).

    Note:
        - Two different skips, both needed:
            used[i]                       -> element already in the perm.
            nums[i] == nums[i - 1] and
            not used[i - 1]               -> value already tried here.
        - Same idea as LeetCode 40 (i > start): skip duplicates among
          siblings, never in depth. In 40 siblings are detected by the
          index, here by used[i - 1].
        - Generating all n! and deduplicating with a set works, but lists
          are not hashable (need tuples) and it wastes work:
          [1] * 8 -> 40320 permutations to keep just one.
"""

import itertools
import math


class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        nums = sorted(nums)  # equal values next to each other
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
                if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                    continue  # same value already tried at this level

                used[i] = True  # choose
                permutation.append(nums[i])
                backtrack()  # explore
                used[i] = False  # undo
                permutation.pop()

        backtrack()
        return permutations


if __name__ == "__main__":
    sol = Solution()

    assert sorted(sol.permuteUnique([1, 1, 2])) == [[1, 1, 2], [1, 2, 1], [2, 1, 1]]
    assert sorted(sol.permuteUnique([1, 2, 3])) == [
        [1, 2, 3],
        [1, 3, 2],
        [2, 1, 3],
        [2, 3, 1],
        [3, 1, 2],
        [3, 2, 1],
    ]
    assert sorted(sol.permuteUnique([0, 1])) == [[0, 1], [1, 0]]
    assert sorted(sol.permuteUnique([1, 1])) == [[1, 1]]
    assert sorted(sol.permuteUnique([1])) == [[1]]
    assert sol.permuteUnique([1] * 8) == [[1] * 8]  # no wasted work

    # Reference: set of itertools permutations (only allowed in the tests)
    for nums in ([1, 2, 3, 4], [2, 1, 1, 2], [3, 3, 0, 3], [1, 2, 1, 2, 3]):
        expected = [list(p) for p in set(itertools.permutations(nums))]
        result = sol.permuteUnique(nums)
        assert sorted(result) == sorted(expected), f"{nums}"
        assert len(result) == len({tuple(p) for p in result}), f"duplicates: {nums}"

    # Count check: multinomial n! / (c1! * c2! * ...)
    nums = [1, 1, 2, 2, 3]
    expected_count = math.factorial(5) // (math.factorial(2) * math.factorial(2))
    assert len(sol.permuteUnique(nums)) == expected_count  # 30

    print("OK")
