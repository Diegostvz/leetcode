"""
LeetCode 55 - Jump Game (Medium)

Problem:


Approach 1 -



    Complexity (m rows, n columns):
        Time:  O(n)
        Space: O(1)

    Note:.

"""


class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n = len(nums)
        look = 0

        while look < n:
            if nums[look] == 0:
                return False
            look += nums[look]
        return True

    def jump_bfs(self, nums: list[int]) -> int:
        """Approach 2 - BFS by levels (preferred for interviews)."""
        n = len(nums)
        jumps = 0
        cur_end = 0  # last index of the current level
        farthest = 0  # farthest index reachable with one more jump

        for i in range(n - 1):  # no need to jump FROM the last index
            farthest = max(farthest, i + nums[i])  # best reach of the level so far
            if i == cur_end:  # current level finished
                jumps += 1
                cur_end = farthest  # next level ends here

        return jumps


if __name__ == "__main__":
    sol = Solution()

    assert sol.canJump([2, 3, 1, 1, 4])  # lc ex 1
    assert not sol.canJump([3, 2, 1, 0, 4])  # lc ex 2
    assert sol.canJump([1])
    assert sol.canJump([1])
    assert sol.canJump([1, 1])
    assert not sol.canJump([0, 1])

    print("OK")
