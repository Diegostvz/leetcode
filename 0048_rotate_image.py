"""
LeetCode 48 - Rotate Image (Medium)

Problem:
    Given an n x n 2D matrix representing an image, rotate the image by
    90 degrees clockwise. The rotation must be done in-place: modify the
    input matrix directly, do not allocate another 2D matrix.

Approach 1 - Reverse the rows, then transpose

    A 90 degree clockwise rotation equals two simple in-place steps:
    1. Reverse the order of the rows (row i <-> row n - 1 - i).
    2. Transpose (swap matrix[r][c] with matrix[c][r] above the diagonal).
    E.g. [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
      -> reverse rows -> [[7, 8, 9], [4, 5, 6], [1, 2, 3]]
      -> transpose    -> [[7, 4, 1], [8, 5, 2], [9, 6, 3]]

    Complexity:
        Time:  O(n^2) -> every element is moved a constant number of times.
        Space: O(1)   -> only swaps, no extra matrix.

    Note:
        - Transpose only the upper triangle (c in range(r + 1, n)): looping
          over the whole matrix swaps every pair twice and undoes it.
        - Lists of lists use matrix[r][c]; matrix[r, c] is NumPy syntax.
        - matrix = matrix[::-1] does NOT work in-place: it rebinds the
          local name to a new list. Swap rows (or matrix.reverse()).
        - In-place functions return None: test the matrix after the call,
          never make the function return it just to pass a test.
        - Counter-clockwise: transpose first, then reverse the rows.
        - Alternative: rotate layer by layer, cycling 4 cells at a time
          (same complexity, easier to get wrong).
"""


class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """

        n = len(matrix)

        def reverse_rows() -> None:
            for i in range(n // 2):
                matrix[i], matrix[n - i - 1] = matrix[n - i - 1], matrix[i]

        def transpose() -> None:
            for r in range(n):
                for c in range(r + 1, n):  # upper triangle only
                    matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]

        reverse_rows()
        transpose()


if __name__ == "__main__":
    sol = Solution()

    cases = (
        (
            [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]],
            [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]],
        ),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[7, 4, 1], [8, 5, 2], [9, 6, 3]]),
        ([[1, 2], [3, 4]], [[3, 1], [4, 2]]),
        ([[1]], [[1]]),
    )

    for matrix, expected in cases:
        assert sol.rotate(matrix) is None  # in-place: returns nothing
        assert matrix == expected, f"{expected}"

    # Four rotations must give back the original matrix
    original = [[r * 5 + c for c in range(5)] for r in range(5)]
    matrix = [row.copy() for row in original]
    for _ in range(4):
        sol.rotate(matrix)
    assert matrix == original

    print("OK")
