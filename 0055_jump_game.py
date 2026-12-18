"""
LeetCode 55 - Jump Game (Medium)

Problem:
    Given an array nums, you start at index 0. nums[i] is the MAXIMUM
    jump length from index i (you may jump any distance from 1 to
    nums[i]). Return True if you can reach the last index, False
    otherwise.

Approach 1 - Greedy farthest reach

    Scan left to right keeping farthest: the farthest index reachable
    from any index visited so far.
    - If i > farthest, index i can't be reached (nor anything after it)
      -> return False.
    - Otherwise update farthest = max(farthest, i + nums[i]).
    If the scan finishes without getting stuck, the last index is
    reachable -> return True.
    All indices in [0, farthest] are reachable: you can always jump
    SHORTER than the maximum, so reachable positions form a contiguous
    block with no gaps.

    Complexity:
        Time:  O(n) -> single pass.
        Space: O(1)

    Note:
        - Always jumping the maximum distance is WRONG: you may land on a
          0 when a shorter jump would have worked ([2, 5, 0, 0] -> True).
          See can_jump_always_max below.
        - Reaching the last index is a win even if it holds a 0
          ([1, 0] -> True, [0] -> True).
        - LeetCode 45 (Jump Game II) asks HOW MANY jumps, assuming the end
          is reachable; it never checks i > farthest. Its result is an int:
          never use an int as a bool (0 jumps would read as False).
        - Same farthest variable as the BFS-by-levels solution of 45: this
          problem is that BFS without counting the levels.
"""


class Solution:
    def canJump(self, nums: list[int]) -> bool:
        """Approach 1 - Greedy farthest reach (submitted solution)."""
        farthest = 0  # farthest index reachable so far
        for i in range(len(nums)):
            if i > farthest:
                return False  # stuck: i can't be reached
            farthest = max(farthest, i + nums[i])
        return True

    def can_jump_always_max(self, nums: list[int]) -> bool:
        """WRONG first attempt, kept for reference: always jumps the max."""
        n = len(nums)
        look = 0
        while look < n:
            if nums[look] == 0:
                return False
            look += nums[look]
        return True


def brute_force(nums: list[int]) -> bool:
    """Reference: explore every possible jump (only used in the tests)."""
    n = len(nums)
    reachable = [False] * n
    reachable[0] = True
    for i in range(n):
        if reachable[i]:
            for j in range(i + 1, min(n, i + nums[i] + 1)):
                reachable[j] = True
    return reachable[-1]


if __name__ == "__main__":
    import random

    sol = Solution()

    cases = (
        ([2, 3, 1, 1, 4], True),  # LeetCode example 1
        ([3, 2, 1, 0, 4], False),  # LeetCode example 2: stuck at the 0
        ([0], True),  # already at the end
        ([1], True),
        ([1, 1], True),
        ([0, 1], False),
        ([1, 0], True),  # 0 at the last index is fine
        ([2, 5, 0, 0], True),  # a shorter jump avoids the 0
        ([2, 0, 0], True),
        ([1, 0, 1], False),
    )

    for nums, expected in cases:
        assert sol.canJump(nums) == expected, f"{nums}"

    # The first attempt fails on the counterexamples
    assert sol.can_jump_always_max([2, 5, 0, 0]) is False  # should be True
    assert sol.can_jump_always_max([1, 0]) is False  # should be True

    # Random check against brute force
    for _ in range(2000):
        nums = [random.randint(0, 3) for _ in range(random.randint(1, 12))]
        assert sol.canJump(nums) == brute_force(nums), f"{nums}"

    print("OK")
