"""
LeetCode 46 - Permutations (Medium)

Problem:


Approach 1 -

    Complexity:
        Time:  O()
        Space: O()


    Note:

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
                # choose: mark used + append
                used[i] = True
                permutation.append(nums[i])
                backtrack()  # explore
                # undo: unmark + pop
                used[i] = False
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
    expected = [list(p) for p in itertools.permutations([1, 2, 3, 4])]
    assert sorted(sol.permute([1, 2, 3, 4])) == sorted(expected)

    print("OK")
