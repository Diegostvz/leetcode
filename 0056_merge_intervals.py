"""
LeetCode 56 - Merge Intervals (Medium)

Problem:
    Given an array of intervals where intervals[i] = [start_i, end_i],
    merge all overlapping intervals and return an array of the
    non-overlapping intervals that cover all the intervals in the input.
    Touching intervals ([1, 4] and [4, 5]) count as overlapping.

Approach 1 - Sort by start, then one pass

    1. Sort the intervals by their start.
    2. Start merged with a copy of the first interval.
    3. For each next [start, end]:
       - start <= last end -> it overlaps the LAST merged interval:
         extend it with last[1] = max(last[1], end).
       - otherwise there is a gap -> append it as a new interval.
    Once sorted, an interval can only overlap the last merged one, never
    an earlier one (those all end before the last one starts).

    Complexity:
        Time:  O(n log n) -> sorting; the merge pass is O(n).
        Space: O(n) -> the sorted copy and the output.

    Note:
        - Two intervals a, b overlap iff a[0] <= b[1] AND a[1] >= b[0];
          with OR almost every pair "overlaps".
        - Without sorting, one interval can bridge two already separated
          ones ([1, 2], [5, 6], [2, 5]) -> messy and O(n^2).
        - The merged start never changes (sorted -> start >= last[0]);
          only the end is updated.
        - Use max for the end: an interval can lie inside another
          ([1, 10] and [2, 3] -> [1, 10]).
        - last = merged[-1] points to the same list, so last[1] = ...
          updates merged in place. Copy the first interval so the input
          is not modified.
        - Indices must be ints: merged[last] with a list -> TypeError.
"""


class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals = sorted(intervals, key=lambda iv: iv[0])
        merged = [intervals[0].copy()]  # copy: don't modify the input

        for start, end in intervals[1:]:
            last = merged[-1]
            if start <= last[1]:
                last[1] = max(last[1], end)  # overlaps: extend the last one
            else:
                merged.append([start, end])  # gap: new interval

        return merged


def brute_force(intervals: list[list[int]]) -> list[list[int]]:
    """Reference: mark every covered point on a fine grid (tests only)."""
    # Work on doubled coordinates so touching intervals stay connected
    points = set()
    for start, end in intervals:
        points.update(range(2 * start, 2 * end + 1))
    result = []
    for p in sorted(points):
        if result and p == result[-1][1] + 1:
            result[-1][1] = p
        else:
            result.append([p, p])
    return [[s // 2, e // 2] for s, e in result]


if __name__ == "__main__":
    import random

    sol = Solution()

    cases = (
        ([[1, 3], [2, 6], [8, 10], [15, 18]], [[1, 6], [8, 10], [15, 18]]),  # LC 1
        ([[1, 4], [4, 5]], [[1, 5]]),  # LC 2: touching intervals merge
        ([[4, 7], [1, 4]], [[1, 7]]),  # LC 3: unsorted input
        ([[0, 1], [2, 3]], [[0, 1], [2, 3]]),  # gap: nothing to merge
        ([[1, 2], [5, 6], [2, 5]], [[1, 6]]),  # one interval bridges two
        ([[1, 10], [2, 3]], [[1, 10]]),  # one inside the other
        ([[5, 5]], [[5, 5]]),  # single point interval
        ([[1, 4], [0, 0]], [[0, 0], [1, 4]]),
    )

    for intervals, expected in cases:
        original = [iv.copy() for iv in intervals]
        assert sol.merge(intervals) == expected, f"{intervals}"
        assert intervals == original, f"input modified: {original}"

    # Random check against brute force
    for _ in range(1000):
        intervals = []
        for _ in range(random.randint(1, 8)):
            a, b = sorted(random.randint(0, 20) for _ in range(2))
            intervals.append([a, b])
        assert sol.merge(intervals) == brute_force(intervals), f"{intervals}"

    print("OK")
