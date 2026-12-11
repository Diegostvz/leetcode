"""
LeetCode 51 - N-Queens (Hard)

Problem:
    Place n queens on an n x n chessboard so that no two queens attack
    each other (no shared row, column or diagonal). Return all distinct
    solutions, each as a list of strings where 'Q' is a queen and '.' an
    empty square. The answer may be returned in any order.

Approach 1 - Backtracking row by row with 3 sets

    There is exactly one queen per row, so go row by row and only choose
    the COLUMN of the queen in each row.
    Check if (r, c) is safe in O(1) with three sets:
    - cols: occupied columns.
    - diag: occupied "\\" diagonals -> r - c is constant along each one.
    - anti: occupied "/" diagonals  -> r + c is constant along each one.
    For each row r, try every column c that is not attacked:
    choose (append to queens + add to the 3 sets) -> explore (row r + 1)
    -> undo (pop + remove from the 3 sets). When r == n all queens are
    placed: build the board from queens and save it.

    Complexity:
        Time:  O(n!) -> at most n choices in the first row, n - 1 in the
               second, ... (pruning makes it much smaller in practice),
               plus O(n^2) to build each solution board.
        Space: O(n) -> recursion depth, queens and the 3 sets
               (output list not counted).

    Note:
        - Same template as 37 / 39 / 46: choose -> explore -> undo.
        - Undo must mirror choose exactly: 4 additions -> 4 removals.
        - A diagonal is identified by a single number: r - c ("\\") or
          r + c ("/"). Add those to diag / anti, not c.
        - queens starts empty: use append / pop(), not queens[r] = c.
        - Row string: "." * c + "Q" + "." * (n - c - 1).
        - Known counts: n = 1..9 -> 1, 0, 0, 2, 10, 4, 40, 92, 352.
"""


class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:

        solutions = []
        queens = []  # queens[r] = column of the queen in row r
        cols, diag, anti = set(), set(), set()

        def backtrack(r: int) -> None:
            if r == n:
                solutions.append(["." * c + "Q" + "." * (n - c - 1) for c in queens])
                return
            for c in range(n):
                if c in cols or r - c in diag or r + c in anti:
                    continue  # attacked by a previous queen
                queens.append(c)  # choose
                cols.add(c)
                diag.add(r - c)
                anti.add(r + c)
                backtrack(r + 1)  # explore
                queens.pop()  # undo
                cols.remove(c)
                diag.remove(r - c)
                anti.remove(r + c)

        backtrack(0)
        return solutions


def is_valid_board(board: list[str]) -> bool:
    """Check a board independently: n x n, n queens, none attacking."""
    n = len(board)
    if any(len(row) != n or set(row) - {"Q", "."} for row in board):
        return False
    queens = [
        (r, c) for r, row in enumerate(board) for c, ch in enumerate(row) if ch == "Q"
    ]
    if len(queens) != n:
        return False
    for i, (r1, c1) in enumerate(queens):
        for r2, c2 in queens[i + 1 :]:
            if r1 == r2 or c1 == c2 or abs(r1 - r2) == abs(c1 - c2):
                return False  # same row, column or diagonal
    return True


if __name__ == "__main__":
    sol = Solution()

    # Small cases written explicitly
    assert sorted(sol.solveNQueens(4)) == sorted(
        [
            [".Q..", "...Q", "Q...", "..Q."],
            ["..Q.", "Q...", "...Q", ".Q.."],
        ]
    )
    assert sol.solveNQueens(1) == [["Q"]]
    assert sol.solveNQueens(2) == []
    assert sol.solveNQueens(3) == []

    # Larger cases: check the number of solutions (known values),
    # that every board is valid and that there are no duplicates
    known_counts = {1: 1, 2: 0, 3: 0, 4: 2, 5: 10, 6: 4, 7: 40, 8: 92, 9: 352}
    for n, count in known_counts.items():
        solutions = sol.solveNQueens(n)
        assert len(solutions) == count, f"n = {n}: {len(solutions)} != {count}"
        assert all(is_valid_board(board) for board in solutions), f"n = {n}"
        assert len({tuple(board) for board in solutions}) == count, f"n = {n} dup"

    # The validator itself must reject wrong boards
    assert not is_valid_board(["Q.", ".Q"])  # diagonal attack
    assert not is_valid_board(["QQ", ".."])  # same row

    print("OK")
