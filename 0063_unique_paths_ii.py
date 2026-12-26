"""
LeetCode 63 - Unique Paths II (Medium)

Problem:
    A robot is at the top-left corner of an m x n grid and can only move
    RIGHT or DOWN. Some cells hold an obstacle (obstacleGrid[r][c] == 1)
    that the robot cannot enter. How many unique paths are there to the
    bottom-right corner? (1 <= m, n <= 100; the answer is at most 2 * 10^9.)

Key idea (same DP as LeetCode 62, obstacles count as 0 paths):
    The last step into (r, c) comes from above or from the left, so

        paths(r, c) = 0                                if (r, c) is an obstacle
        paths(r, c) = paths(r - 1, c) + paths(r, c - 1) otherwise

    The closed formula C(m + n - 2, m - 1) from 62 no longer works: the DP
    table does, because an obstacle simply contributes 0 paths.

Approach 1 - Bottom-up DP table

    1. Start cell: 1 path, or 0 if it holds an obstacle.
    2. First column: each cell copies the one above (only way in), or 0 if
       it is an obstacle. Once an obstacle appears, everything below it is
       blocked too.
    3. First row: same, copying the cell to the left.
    4. Inner cells: 0 if obstacle, otherwise above + left.
    Keep the original grid untouched and write into a separate table, so
    the obstacles can always be checked.

    Complexity:
        Time:  O(m * n)
        Space: O(m * n) (reducible to O(n) with a single row, as in 62)

    Note:
        - The first row / column are NOT all 1 anymore: an obstacle blocks
          every cell after it ([[0, 1, 0]] -> 0).
        - Inside the double loop, check the obstacle BEFORE summing, or
          the obstacle cell gets overwritten with a positive count.
        - Index -1 trap (again, as in 53 and 58): looping the first column
          from r = 0 with paths[r - 1][0] reads the LAST row instead of
          failing. Handle the start cell explicitly and loop from 1.
        - A matrix comprehension needs nested lists:
          [[... for c in range(n)] for r in range(m)]; two for clauses in
          one comprehension build a flat list.
        - Obstacle on the start or on the target -> 0.
"""

import math


class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:

        m = len(obstacleGrid)
        n = len(obstacleGrid[0])

        paths = [[0] * n for _ in range(m)]
        paths[0][0] = 0 if obstacleGrid[0][0] == 1 else 1  # start cell

        for r in range(1, m):  # first column: only from above
            paths[r][0] = 0 if obstacleGrid[r][0] == 1 else paths[r - 1][0]

        for c in range(1, n):  # first row: only from the left
            paths[0][c] = 0 if obstacleGrid[0][c] == 1 else paths[0][c - 1]

        for r in range(1, m):
            for c in range(1, n):
                if obstacleGrid[r][c] == 1:
                    paths[r][c] = 0  # obstacle: no path goes through it
                else:
                    paths[r][c] = paths[r - 1][c] + paths[r][c - 1]  # above + left

        return paths[m - 1][n - 1]


def brute_force(grid: list[list[int]]) -> int:
    """Reference: walk every path recursively (tests only, small grids)."""
    m, n = len(grid), len(grid[0])

    def walk(r: int, c: int) -> int:
        if r >= m or c >= n or grid[r][c] == 1:
            return 0
        if (r, c) == (m - 1, n - 1):
            return 1
        return walk(r + 1, c) + walk(r, c + 1)

    return walk(0, 0)


if __name__ == "__main__":
    import random

    sol = Solution()

    cases = (
        ([[0, 0, 0], [0, 1, 0], [0, 0, 0]], 2),  # LeetCode example 1
        ([[0, 1], [0, 0]], 1),  # LeetCode example 2
        ([[1]], 0),  # obstacle on the start (and target)
        ([[0]], 1),
        ([[1, 0], [0, 0]], 0),  # obstacle on the start
        ([[0, 0], [0, 1]], 0),  # obstacle on the target
        ([[0, 1, 0]], 0),  # first row blocked
        ([[0], [1], [0]], 0),  # first column blocked
        ([[0, 0, 0, 0]], 1),  # single row, no obstacles
    )

    for grid, expected in cases:
        assert sol.uniquePathsWithObstacles(grid) == expected, f"{grid}"

    # No obstacles -> same as LeetCode 62: C(m + n - 2, m - 1)
    for m in range(1, 13):
        for n in range(1, 13):
            grid = [[0] * n for _ in range(m)]
            assert sol.uniquePathsWithObstacles(grid) == math.comb(m + n - 2, m - 1)

    # Random grids against brute force
    for _ in range(1000):
        m, n = random.randint(1, 6), random.randint(1, 6)
        grid = [
            [1 if random.random() < 0.25 else 0 for _ in range(n)] for _ in range(m)
        ]
        assert sol.uniquePathsWithObstacles(grid) == brute_force(grid), f"{grid}"

    print("OK")
