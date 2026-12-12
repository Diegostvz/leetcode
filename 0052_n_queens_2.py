"""
LeetCode 52 - N-Queens II (Hard)

Problem:
    Place n queens on an n x n chessboard so that no two queens attack
    each other (no shared row, column or diagonal). Return the NUMBER of
    distinct solutions.

Approach 1 - Backtracking that returns the count (no shared state)

    Same search as LeetCode 51 (one queen per row, choose its column,
    3 sets for O(1) attack checks), but boards are not built: only
    counted. backtrack(r) returns how many solutions exist from row r on,
    given the queens already placed:
    - r == n -> all queens placed -> 1 solution.
    - Otherwise, for every safe column c: choose -> add backtrack(r + 1)
      to a local count -> undo. Return count (0 if no column worked).
    The answer is backtrack(0).
    Sets used to check if (r, c) is safe:
    - cols: occupied columns.
    - diag: occupied "\\" diagonals -> r - c is constant along each one.
    - anti: occupied "/" diagonals  -> r + c is constant along each one.

    Complexity:
        Time:  O(n!) -> at most n choices in the first row, n - 1 in the
               second, ... (pruning makes it much smaller in practice).
               No O(n^2) board building, unlike 51.
        Space: O(n) -> recursion depth and the 3 sets.

Approach 2 - Shared counter with nonlocal

    Same backtracking, but backtrack returns nothing and a counter
    defined in the outer function is incremented at every full board.
    It needs `nonlocal solutions` inside backtrack.

    Complexity: same as Approach 1.

    Note:
        - Python scope trap: an inner function can READ an outer variable,
          but ASSIGNING to it (solutions += 1) makes it local ->
          UnboundLocalError. Use nonlocal, or return the value instead.
        - In 51, solutions.append(...) worked without nonlocal because it
          MODIFIES the list, it does not rebind the name. ints are
          immutable, so += always rebinds.
        - A recursive function that returns a value must return it on
          EVERY path: a missing return gives None (TypeError on +=).
        - "Count the solutions below" pattern: result(r) = sum of
          result(r + 1) over valid choices -> same shape as counting paths
          in DP problems.
        - Known counts: n = 1..9 -> 1, 0, 0, 2, 10, 4, 40, 92, 352.
"""


class Solution:
    def totalNQueens(self, n: int) -> int:
        """Approach 1 - Backtracking that returns the count."""
        cols, diag, anti = set(), set(), set()

        def backtrack(r: int) -> int:
            if r == n:
                return 1  # one complete solution
            count = 0
            for c in range(n):
                if c in cols or r - c in diag or r + c in anti:
                    continue  # attacked by a previous queen
                cols.add(c)  # choose
                diag.add(r - c)
                anti.add(r + c)
                count += backtrack(r + 1)  # explore: add the solutions below
                cols.remove(c)  # undo
                diag.remove(r - c)
                anti.remove(r + c)
            return count  # 0 if no column worked

        return backtrack(0)

    def total_n_queens_nonlocal(self, n: int) -> int:
        """Approach 2 - Shared counter with nonlocal."""
        solutions = 0
        cols, diag, anti = set(), set(), set()

        def backtrack(r: int) -> None:
            nonlocal solutions  # assign to the outer variable
            if r == n:
                solutions += 1
                return
            for c in range(n):
                if c in cols or r - c in diag or r + c in anti:
                    continue  # attacked by a previous queen
                cols.add(c)  # choose
                diag.add(r - c)
                anti.add(r + c)
                backtrack(r + 1)  # explore
                cols.remove(c)  # undo
                diag.remove(r - c)
                anti.remove(r + c)

        backtrack(0)
        return solutions


if __name__ == "__main__":
    sol = Solution()

    known_counts = {1: 1, 2: 0, 3: 0, 4: 2, 5: 10, 6: 4, 7: 40, 8: 92, 9: 352}
    for n, expected in known_counts.items():
        assert sol.totalNQueens(n) == expected, f"approach 1: n = {n}"
        assert sol.total_n_queens_nonlocal(n) == expected, f"approach 2: n = {n}"

    print("OK")
