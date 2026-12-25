"""
LeetCode 62 - Unique Paths (Medium)

Problem:
    A robot is at the top-left corner of an m x n grid and can only move
    RIGHT or DOWN. How many unique paths are there to the bottom-right
    corner? (1 <= m, n <= 100; the answer is at most 2 * 10^9.)

Key idea (count, don't walk):
    Every path is valid (no obstacles, no revisits), so backtracking would
    walk all of them one by one -> exponential. Instead count them: the last
    step into (r, c) comes either from above or from the left, so

        paths(r, c) = paths(r - 1, c) + paths(r, c - 1)

    Base cases: every cell of the first row or the first column is reached
    in exactly 1 way (a straight line). The table is Pascal's triangle,
    rotated.

Approach 1 - Bottom-up DP table (submitted solution)

    Fill an m x n table initialised to 1 (the base cases) row by row; each
    inner cell is the sum of the cell above and the cell to the left.

    Complexity:
        Time:  O(m * n)
        Space: O(m * n)

Approach 2 - DP with a single row

    Row r only depends on row r - 1, so keep one list of length n. In
    row[c] += row[c - 1], row[c] still holds the value from the row above
    (paths from above) and row[c - 1] was just updated (paths from the
    left).

    Complexity:
        Time:  O(m * n)
        Space: O(n)

Approach 3 - Top-down recursion with memoization

    dfs(r, c) = number of paths from (0, 0) to (r, c). Same recurrence and
    base cases, computed on demand; @cache stores each (r, c) so it is
    solved once (same technique as LeetCode 44).

    Complexity:
        Time:  O(m * n) -> one computation per cell.
        Space: O(m * n) -> cache + O(m + n) recursion depth.

Approach 4 - Combinatorics

    Every path has exactly (m - 1) DOWN moves and (n - 1) RIGHT moves, in
    some order. Choosing the positions of the DOWN moves among the
    m + n - 2 steps fixes the path:

        paths = C(m + n - 2, m - 1)

    Complexity:
        Time:  O(min(m, n)) -> math.comb.
        Space: O(1)

    Note:
        - C(m + n - 2, 2) is WRONG: it matches the LeetCode examples only
          because both have m = 3. (1, 1) -> 1 and (1, 10) -> 1 expose it.
        - Build the table as [[1] * n for _ in range(m)]: [0] * (m * n) is
          a flat list, and [[1] * n] * m repeats the SAME row.
        - Initialise to 1, not 0: the first row / column are the base cases
          and the loops starting at 1 never touch them.
        - List of lists: paths[r][c], not paths[r, c] (NumPy syntax).
        - Tests use assert, never print: a printed wrong value goes unseen.
        - LeetCode 63 adds obstacles: the formula no longer works, the DP
          table does (an obstacle cell has 0 paths).
"""

import math
from functools import cache


class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        """Approach 1 - Bottom-up DP table (submitted solution)."""
        paths = [[1] * n for _ in range(m)]  # first row / column = 1

        for r in range(1, m):
            for c in range(1, n):
                paths[r][c] = paths[r - 1][c] + paths[r][c - 1]  # above + left

        return paths[m - 1][n - 1]

    def unique_paths_one_row(self, m: int, n: int) -> int:
        """Approach 2 - DP with a single row, O(n) space."""
        row = [1] * n  # first row

        for _ in range(1, m):
            for c in range(1, n):
                row[c] += row[c - 1]  # row[c]: from above, row[c - 1]: from the left

        return row[n - 1]

    def unique_paths_memo(self, m: int, n: int) -> int:
        """Approach 3 - Top-down recursion with memoization."""

        @cache
        def dfs(r: int, c: int) -> int:
            if r == 0 or c == 0:
                return 1  # first row or first column: one straight path
            return dfs(r - 1, c) + dfs(r, c - 1)  # from above + from the left

        return dfs(m - 1, n - 1)

    def unique_paths_analytical(self, m: int, n: int) -> int:
        """Approach 4 - Combinatorics: C(m + n - 2, m - 1)."""
        return math.comb((m - 1) + (n - 1), m - 1)


if __name__ == "__main__":
    sol = Solution()
    methods = (
        sol.uniquePaths,
        sol.unique_paths_one_row,
        sol.unique_paths_memo,
        sol.unique_paths_analytical,
    )

    cases = (
        (3, 7, 28),  # LeetCode example 1
        (3, 2, 3),  # LeetCode example 2
        (1, 1, 1),  # already at the target
        (1, 10, 1),  # single row
        (10, 1, 1),  # single column
        (3, 3, 6),
        (100, 1, 1),
        (23, 12, 193536720),
    )

    for method in methods:
        for m, n, expected in cases:
            assert method(m, n) == expected, (method.__name__, m, n)

    # All approaches agree for every size up to 30 x 30
    for m in range(1, 31):
        for n in range(1, 31):
            results = {method(m, n) for method in methods}
            assert len(results) == 1, (m, n, results)

    print("OK")
