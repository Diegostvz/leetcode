"""
LeetCode 57 - Insert Interval (Medium)

Problem:
    Given a list of non-overlapping intervals sorted by their start, and
    a new interval newInterval, insert newInterval into intervals so that
    the result is still sorted and non-overlapping (merge if necessary).

Approach 1 - One pass in three phases

    Since intervals is already sorted and non-overlapping, newInterval
    splits it into three consecutive zones:
    1. Intervals that end before newInterval starts (end < new_start):
       copy them as they are.
    2. Intervals that overlap newInterval (start <= new_end): merge them
       into it, growing new_start with min and new_end with max. Then
       append the merged newInterval.
    3. The rest (they start after new_end): copy them as they are.
    The index i keeps moving through the three phases, so every interval
    is looked at exactly once.

    Complexity:
        Time:  O(n) -> single pass.
        Space: O(n) -> the output list.

    Note:
        - merge(intervals + [newInterval]) from LeetCode 56 also works but
          is O(n log n) (it sorts): it wastes the guarantees that the input
          is already sorted and non-overlapping.
        - [intervals, newInterval] is a list of 2 elements, not the
          intervals plus one: use intervals + [newInterval].
        - After phase 1, intervals[i][1] >= new_start, so overlap reduces
          to intervals[i][0] <= new_end (also catches intervals that lie
          completely inside newInterval).
        - In phase 2 merge with intervals[i], and keep growing new_start /
          new_end, not the original newInterval values.
        - Compare VALUES (intervals[i][1]) not INDICES (i) with new_start.
        - Every while loop must advance i, or it never ends.
"""


class Solution:
    def insert(
        self, intervals: list[list[int]], newInterval: list[int]
    ) -> list[list[int]]:

        result = []
        new_start, new_end = newInterval
        i, n = 0, len(intervals)

        # 1. intervals that end before newInterval starts
        while i < n and intervals[i][1] < new_start:
            result.append(intervals[i].copy())
            i += 1

        # 2. intervals that overlap newInterval: merge them into it
        while i < n and intervals[i][0] <= new_end:
            new_start = min(new_start, intervals[i][0])
            new_end = max(new_end, intervals[i][1])
            i += 1
        result.append([new_start, new_end])

        # 3. the rest
        while i < n:
            result.append(intervals[i].copy())
            i += 1

        return result


def merge(intervals: list[list[int]]) -> list[list[int]]:
    """LeetCode 56, used as an O(n log n) reference in the tests."""
    intervals = sorted(intervals, key=lambda iv: iv[0])
    merged = [intervals[0].copy()]
    for start, end in intervals[1:]:
        last = merged[-1]
        if start <= last[1]:
            last[1] = max(last[1], end)
        else:
            merged.append([start, end])
    return merged


if __name__ == "__main__":
    import random

    sol = Solution()

    cases = (
        ([[1, 3], [6, 9]], [2, 5], [[1, 5], [6, 9]]),  # LC example 1
        (
            [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]],
            [4, 8],
            [[1, 2], [3, 10], [12, 16]],
        ),  # LC example 2: [6, 7] lies inside [4, 8]
        ([], [5, 7], [[5, 7]]),  # empty list
        ([[1, 3], [6, 9]], [10, 11], [[1, 3], [6, 9], [10, 11]]),  # after all
        ([[3, 5], [6, 9]], [0, 1], [[0, 1], [3, 5], [6, 9]]),  # before all
        ([[1, 2], [6, 9]], [4, 5], [[1, 2], [4, 5], [6, 9]]),  # in a gap
        ([[2, 3], [5, 6]], [1, 10], [[1, 10]]),  # covers everything
        ([[1, 5]], [2, 3], [[1, 5]]),  # inside an existing one
        ([[1, 5]], [5, 7], [[1, 7]]),  # touching counts as overlap
    )

    for intervals, new, expected in cases:
        original = [iv.copy() for iv in intervals]
        assert sol.insert(intervals, new) == expected, f"{intervals}, {new}"
        assert intervals == original, f"input modified: {original}"

    # Random check against merge (LeetCode 56)
    for _ in range(1000):
        # build sorted, non-overlapping intervals
        points = sorted(random.sample(range(0, 40), 2 * random.randint(0, 6)))
        intervals = [[points[k], points[k + 1]] for k in range(0, len(points), 2)]
        a, b = sorted(random.randint(0, 40) for _ in range(2))
        expected = merge(intervals + [[a, b]])
        assert sol.insert(intervals, [a, b]) == expected, f"{intervals}, {[a, b]}"

    print("OK")
