"""
LeetCode 54 - Spiral Matrix (Medium)

Problem:
    Given an m x n matrix, return all elements of the matrix in spiral
    order (clockwise, starting at the top-left corner).

Approach 1 - Four shrinking boundaries

    Keep the limits of the part still to visit: top, bottom, left, right.
    Repeat the 4-step cycle while top <= bottom and left <= right:
    1. Top row, left -> right.            Then top += 1.
    2. Right column, top -> bottom.       Then right -= 1.
    3. If top <= bottom: bottom row, right -> left.   Then bottom -= 1.
    4. If left <= right: left column, bottom -> top.  Then left += 1.
    Each step "closes" one side by moving its boundary inwards, so no
    "seen" matrix is needed.

    Complexity (m rows, n columns):
        Time:  O(m * n) -> every element is visited exactly once.
        Space: O(1) extra (output list not counted).

    Note:
        - The checks in steps 3 and 4 are essential: when only one row
          (or one column) is left, steps 1-2 already covered it, and
          without the check it would be added twice (back and forth).
        - The matrix is m x n, not necessarily square: use len(matrix)
          for rows and len(matrix[0]) for columns.
        - The spiral is a cycle of 4 moves (right, down, left, up): if you
          simulate it with a counter, use counter % 4.
        - Alternative: simulate with a direction vector and a "seen"
          matrix, turning right when the next cell is out of bounds or
          already seen. Same time, O(m * n) extra space.
"""


class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        result = []
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1

        while top <= bottom and left <= right:
            # 1. top row, left -> right
            for c in range(left, right + 1):
                result.append(matrix[top][c])
            top += 1

            # 2. right column, top -> bottom
            for r in range(top, bottom + 1):
                result.append(matrix[r][right])
            right -= 1

            # 3. bottom row, right -> left (only if a row is still left)
            if top <= bottom:
                for c in range(right, left - 1, -1):
                    result.append(matrix[bottom][c])
                bottom -= 1

            # 4. left column, bottom -> top (only if a column is still left)
            if left <= right:
                for r in range(bottom, top - 1, -1):
                    result.append(matrix[r][left])
                left += 1

        return result


if __name__ == "__main__":
    sol = Solution()

    cases = (
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1, 2, 3, 6, 9, 8, 7, 4, 5]),  # LeetCode 1
        (
            [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],
            [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7],
        ),  # LeetCode 2: not square
        ([[7]], [7]),
        ([[1, 2, 3]], [1, 2, 3]),  # single row: needs the check in step 3
        ([[1], [2], [3]], [1, 2, 3]),  # single column: needs the check in step 4
        ([[1, 2], [3, 4]], [1, 2, 4, 3]),
        ([[1, 2], [3, 4], [5, 6]], [1, 2, 4, 6, 5, 3]),  # tall
        ([[1, 2, 3], [4, 5, 6]], [1, 2, 3, 6, 5, 4]),  # wide
    )

    for matrix, expected in cases:
        assert sol.spiralOrder(matrix) == expected, f"{matrix}"

    # Every element appears exactly once, for many shapes
    for m in range(1, 7):
        for n in range(1, 7):
            matrix = [[r * n + c for c in range(n)] for r in range(m)]
            assert sorted(sol.spiralOrder(matrix)) == list(range(m * n)), f"{m}x{n}"

    print("OK")
