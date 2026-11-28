"""
LeetCode 40 - Combination Sum II (Medium)

Problem:
    Given a collection of candidate numbers (may contain duplicates) and a
    target number, find all unique combinations in candidates where the
    numbers sum to target. Each number in candidates may only be used
    once in a combination. The solution set must not contain duplicate
    combinations.

Approach 1 - Backtracking with start index + skip duplicates at same level

    Same template as LeetCode 39 (choose -> explore -> undo) with two
    changes:
    1. Recurse with i + 1 instead of i -> each element is used once.
    2. Skip candidates[i] if i > start and it equals candidates[i - 1]
       -> the same value is never tried twice as siblings in the tree.
    Sorting puts equal values together (needed for the skip) and allows
    pruning with break when candidates[i] > remaining.

    Complexity (n = len(candidates)):
        Time:  O(2^n * n) -> each element is either in or out of a
               combination; copying a solution costs up to O(n).
        Space: O(n) recursion depth and current combination
               (output list not counted).

    Note:
        - Use i > start, NOT i > 0: skip duplicates only among siblings
          (same loop). Using the second 1 deeper, after the first 1, is
          valid -> [1, 1, 6]. With i > 0 that solution would be lost.
        - continue (not break) for duplicates: later values may still fit.
        - 39 vs 40: backtrack(i, ...) allows reuse; backtrack(i + 1, ...)
          uses each element once.
"""


class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:

        candidates = sorted(candidates)

        combinations = []
        combination = []

        def backtrack(start: int, remaining: int) -> None:
            if remaining == 0:
                combinations.append(combination.copy())
                return

            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i - 1]:
                    continue  # same value already tried at this level
                elem = candidates[i]
                if elem > remaining:
                    break  # sorted -> every later candidate overshoots too
                combination.append(elem)  # choose
                backtrack(
                    i + 1, remaining - elem
                )  # explore (i + 1: each element used once)
                combination.pop()  # undo

        backtrack(0, target)
        return combinations


if __name__ == "__main__":
    sol = Solution()

    cases = (
        ([10, 1, 2, 7, 6, 1, 5], 8, [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]),
        ([2, 5, 2, 1, 2], 5, [[1, 2, 2], [5]]),
        ([1, 1, 1], 2, [[1, 1]]),  # skip siblings, allow depth
        ([2], 1, []),
        ([2, 3, 6, 7], 7, [[7]]),  # no reuse: [2, 2, 3] is not valid here
    )

    for candidates, target, expected in cases:
        result = sol.combinationSum2(candidates, target)
        assert sorted(result) == sorted(expected), f"{candidates}, {target}"
        assert len(result) == len({tuple(c) for c in result}), "duplicates"

    print("OK")
