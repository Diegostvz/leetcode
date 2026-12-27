"""
LeetCode 64 - Minimum Path Sum (Medium)

Problem:
    Given an m x n grid of non-negative integers, find a path from the
    top-left to the bottom-right corner that minimises the sum of the
    numbers along it. You can only move RIGHT or DOWN.
    (1 <= m, n <= 200, 0 <= grid[r][c] <= 200.)

Key idea (same grid DP as LeetCode 62 / 63, min instead of sum):
    The last step into (r, c) comes from above or from the left, so the
    cheapest path to (r, c) is the cheaper of those two plus the cell itself:

        best(r, c) = grid[r][c] + min(best(r - 1, c), best(r, c - 1))

    Base cases:
    - best(0, 0) = grid[0][0]
    - First row: only reachable from the left -> running sum of the row.
    - First column: only reachable from above -> running sum of the column.

Approach 1 - Bottom-up DP table (submitted solution)

    Fill the start cell, then the first column, then the first row, then
    every inner cell with the recurrence. The answer is best[m - 1][n - 1].

    Complexity:
        Time:  O(m * n) -> every cell computed once.
        Space: O(m * n) -> the table.

Approach 2 - DP with a single row

    Row r only depends on row r - 1, so keep one list of length n:
    row[c] = grid[r][c] + min(row[c], row[c - 1]), where row[c] still holds
    the value from the row above and row[c - 1] was just updated.

    Complexity:
        Time:  O(m * n)
        Space: O(n)

    Note:
        - Backtracking with pruning (cut a path once it exceeds the best
          sum) is valid because values are non-negative (a sum never
          decreases), but it still walks paths one by one: exponential in
          the worst case. The DP solves each cell once.
        - The base cases are NOT optional: left at 0, the first row /
          column would always win the min and the result is wrong.
        - O(1) extra space is possible by writing best into grid itself,
          but that modifies the input: ask before doing it in an interview.
        - Brute force: outside the grid return math.inf (never 0), so min
          never picks a path that leaves the grid.
        - When copying code from a previous problem, review ALL of it,
          tests included.
"""

import math


class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        """Approach 1 - Bottom-up DP table (submitted solution)."""
        m = len(grid)
        n = len(grid[0])
        best = [[0] * n for _ in range(m)]
        best[0][0] = grid[0][0]  # start cell

        for r in range(1, m):  # first column: only from above
            best[r][0] = best[r - 1][0] + grid[r][0]

        for c in range(1, n):  # first row: only from the left
            best[0][c] = best[0][c - 1] + grid[0][c]

        for r in range(1, m):
            for c in range(1, n):
                best[r][c] = grid[r][c] + min(best[r - 1][c], best[r][c - 1])

        return best[m - 1][n - 1]

    def min_path_sum_one_row(self, grid: list[list[int]]) -> int:
        """Approach 2 - DP with a single row, O(n) space."""
        n = len(grid[0])
        row = [0] * n
        row[0] = grid[0][0]
        for c in range(1, n):  # first row: running sum
            row[c] = row[c - 1] + grid[0][c]

        for r in range(1, len(grid)):
            row[0] += grid[r][0]  # first column: only from above
            for c in range(1, n):
                row[c] = grid[r][c] + min(row[c], row[c - 1])  # above, left

        return row[n - 1]


def brute_force(grid: list[list[int]]) -> float:
    """Reference: walk every path recursively (tests only, small grids)."""
    m, n = len(grid), len(grid[0])

    def walk(r: int, c: int) -> float:
        if r >= m or c >= n:
            return math.inf  # outside the grid: not a valid path
        if (r, c) == (m - 1, n - 1):
            return grid[r][c]
        return grid[r][c] + min(walk(r + 1, c), walk(r, c + 1))

    return walk(0, 0)


if __name__ == "__main__":
    import random

    sol = Solution()
    methods = (sol.minPathSum, sol.min_path_sum_one_row)

    cases = (
        ([[1, 3, 1], [1, 5, 1], [4, 2, 1]], 7),  # LeetCode example 1
        ([[1, 2, 3], [4, 5, 6]], 12),  # LeetCode example 2
        ([[1]], 1),  # one element
        ([[0]], 0),
        ([[1, 0], [0, 0]], 1),  # two best paths
        ([[1, 2, 3]], 6),  # single row
        ([[1], [2], [3]], 6),  # single column
        ([[1, 9, 9], [1, 9, 9], [1, 1, 1]], 5),  # best path hugs the borders
    )

    for method in methods:
        for grid, expected in cases:
            assert method(grid) == expected, (method.__name__, grid)

    # Random grids against brute force
    for _ in range(1000):
        m, n = random.randint(1, 6), random.randint(1, 6)
        grid = [[random.randint(0, 9) for _ in range(n)] for _ in range(m)]
        expected = brute_force(grid)
        for method in methods:
            assert method(grid) == expected, (method.__name__, grid)

    # Input is not modified
    grid = [[1, 3, 1], [1, 5, 1], [4, 2, 1]]
    original = [row.copy() for row in grid]
    for method in methods:
        method(grid)
    assert grid == original

    print("OK")
