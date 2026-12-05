"""
LeetCode 45 - Jump Game II (Medium)

Problem:
    Given an array nums, you start at index 0. nums[i] is the MAXIMUM
    jump length from index i (you may jump any distance from 1 to
    nums[i]). Return the minimum number of jumps to reach the last index.
    The last index is guaranteed to be reachable.

Approach 1 - Greedy: jump to the cell that reaches farthest

    From index i, the next jump can land on any j in [i + 1, i + nums[i]].
    What matters about a landing cell is how far it lets you go next,
    i.e. its reach j + nums[j] (NOT its value nums[j]). So:
    1. If i + nums[i] >= n - 1, one more jump reaches the end.
    2. Otherwise jump to the j in the window with the largest j + nums[j].

    Complexity:
        Time:  O(n) amortized -> the next window starts after the chosen
               j, and the chosen j always lands beyond the previous
               window's end (any cell inside it reaches no farther than
               j), so each index is scanned at most twice.
        Space: O(1) -> max over range() does not build a list.

Approach 2 - BFS by levels (implicit) -> preferred for interviews

    Positions reachable with exactly k jumps form a contiguous block
    (a "level"). Scan left to right keeping:
    - cur_end:  last index reachable with the current number of jumps.
    - farthest: farthest index reachable with ONE more jump, from any
                index seen so far in the current level.
    When i reaches cur_end, the current level is finished: one more
    jump is needed, and the next level ends at farthest.

    Complexity:
        Time:  O(n) -> single pass.
        Space: O(1)

    Note:
        - Choose by reach (j + nums[j]), not by value: [3, 3, 1, 2, 1, 1]
          -> picking value 3 at index 1 gives 3 jumps, reach-wise picking
          index 3 gives 2 jumps.
        - BFS: farthest = max(farthest, i + nums[i]), NOT i + nums[i]:
          it must keep the best reach of the WHOLE level, otherwise a
          later cell with smaller reach overwrites it (extra jump).
        - BFS loops over range(n - 1): jumping FROM the last index would
          count one extra jump.
        - Already at the last index -> 0 jumps ([1], [9]).
        - Brute force (try every jump) is exponential; with memoization
          it becomes an O(n^2) DP. Greedy / BFS is O(n).
"""


class Solution:
    def jump(self, nums: list[int]) -> int:
        """Approach 1 - Greedy: jump to the cell that reaches farthest."""
        i = 0
        n = len(nums)
        jumps = 0

        while i < n - 1:
            if i + nums[i] >= n - 1:
                return jumps + 1  # last index reachable from here
            # choose j in [i + 1, i + nums[i]] maximizing its reach j + nums[j]
            i = max(range(i + 1, i + nums[i] + 1), key=lambda j: j + nums[j])
            jumps += 1

        return jumps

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

    cases = (
        ([2, 3, 1, 1, 4], 2),  # LeetCode example 1
        ([2, 3, 0, 1, 4], 2),  # LeetCode example 2
        ([1, 2, 1, 1, 1], 3),
        ([3, 3, 1, 2, 1, 1], 2),  # choose by reach, not by value
        ([1, 1, 1, 1], 3),  # all ones
        ([5, 1, 1, 1, 1], 1),  # one jump to the end
        ([1], 0),  # already at the end
        ([9], 0),
    )

    for nums, expected in cases:
        assert sol.jump(nums) == expected, f"greedy: {nums}"
        assert sol.jump_bfs(nums) == expected, f"bfs: {nums}"

    print("OK")
