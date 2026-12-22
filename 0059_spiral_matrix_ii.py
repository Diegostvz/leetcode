"""
LeetCode 59 - Spiral Matrix II (Medium)

Problem:
    Given a positive integer n, generate an n x n matrix filled with the
    numbers 1 to n^2 in spiral order (clockwise, starting at the top-left
    corner).

Approach 1 - Four shrinking boundaries (writing instead of reading)

    Same traversal as LeetCode 54, but the data flows the other way:
    54 READS an existing matrix in spiral order; 59 WRITES 1, 2, ..., n^2
    into an empty matrix in spiral order.
    - Start from an n x n matrix of zeros and a counter num = 1.
    - Keep the limits of the part still to fill: top, bottom, left, right.
    - Repeat the 4-step cycle while top <= bottom and left <= right:
      1. Top row, left -> right.            Then top += 1.
      2. Right column, top -> bottom.       Then right -= 1.
      3. If top <= bottom: bottom row, right -> left.   Then bottom -= 1.
      4. If left <= right: left column, bottom -> top.  Then left += 1.
      Each cell visited gets matrix[r][c] = num; num += 1.

    Complexity:
        Time:  O(n^2) -> every cell is written exactly once.
        Space: O(1) extra (the returned matrix not counted).

    Note:
        - No input matrix is needed: build an empty one and a counter.
        - Create rows with [[0] * n for _ in range(n)]; [[0] * n] * n makes
          n references to the SAME row, so writing one writes them all.
        - The checks in steps 3 and 4 are kept from 54: with odd n the
          last ring is a single cell, which steps 1-2 already fill.
        - Test trick: reading the generated matrix in spiral order (54)
          must give 1, 2, ..., n^2.
"""


class Solution:
    def generateMatrix(self, n: int) -> list[list[int]]:

        matrix = [[0] * n for _ in range(n)]  # empty n x n matrix
        num = 1  # next number to write

        top, bottom = 0, n - 1
        left, right = 0, n - 1

        while top <= bottom and left <= right:
            # 1. top row, left -> right
            for c in range(left, right + 1):
                matrix[top][c] = num
                num += 1
            top += 1

            # 2. right column, top -> bottom
            for r in range(top, bottom + 1):
                matrix[r][right] = num
                num += 1
            right -= 1

            # 3. bottom row, right -> left (only if a row is still left)
            if top <= bottom:
                for c in range(right, left - 1, -1):
                    matrix[bottom][c] = num
                    num += 1
                bottom -= 1

            # 4. left column, bottom -> top (only if a column is still left)
            if left <= right:
                for r in range(bottom, top - 1, -1):
                    matrix[r][left] = num
                    num += 1
                left += 1

        return matrix


def spiral_order(matrix: list[list[int]]) -> list[int]:
    """LeetCode 54: read a matrix in spiral order (used in the tests)."""
    result = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1

    while top <= bottom and left <= right:
        for c in range(left, right + 1):
            result.append(matrix[top][c])
        top += 1
        for r in range(top, bottom + 1):
            result.append(matrix[r][right])
        right -= 1
        if top <= bottom:
            for c in range(right, left - 1, -1):
                result.append(matrix[bottom][c])
            bottom -= 1
        if left <= right:
            for r in range(bottom, top - 1, -1):
                result.append(matrix[r][left])
            left += 1

    return result


if __name__ == "__main__":
    sol = Solution()

    cases = (
        (1, [[1]]),  # LeetCode example 2
        (2, [[1, 2], [4, 3]]),
        (3, [[1, 2, 3], [8, 9, 4], [7, 6, 5]]),  # LeetCode example 1
        (4, [[1, 2, 3, 4], [12, 13, 14, 5], [11, 16, 15, 6], [10, 9, 8, 7]]),
    )

    for n, expected in cases:
        assert sol.generateMatrix(n) == expected, f"n = {n}"

    # Reading the generated matrix in spiral order (54) gives 1..n^2
    for n in range(1, 21):
        matrix = sol.generateMatrix(n)
        assert len(matrix) == n and all(len(row) == n for row in matrix), f"n = {n}"
        assert spiral_order(matrix) == list(range(1, n * n + 1)), f"n = {n}"

    print("OK")
