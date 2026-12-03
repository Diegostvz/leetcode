"""
LeetCode 44 - Wildcard Matching (Hard)

Problem:
    Given an input string s and a pattern p, implement wildcard pattern
    matching with support for:
    - '?' matches any single character.
    - '*' matches any sequence of characters (including the empty one).
    The matching must cover the ENTIRE input string, not just a part.

Approach 1 - Top-down recursion with memoization

    dfs(i, j) answers: does s[i:] match p[j:]?
    Base cases:
    - p exhausted (j == n): match only if s is exhausted too (i == m).
    - s exhausted (i == m): match only if every remaining char of p
      is '*' (they can all match the empty sequence).
    Recursive cases:
    - p[j] == '*': two options
        dfs(i, j + 1) -> '*' matches nothing, skip it.
        dfs(i + 1, j) -> '*' consumes s[i] and may keep consuming.
    - p[j] == '?' or p[j] == s[i]: consume one char from both.
    - Otherwise: mismatch -> False.
    @cache stores each (i, j) result, so every state is solved once.

    Complexity (m = len(s), n = len(p)):
        Time:  O(m * n) -> at most (m + 1) * (n + 1) states, O(1) each
               (base case 2 is O(n) but runs once per j).
        Space: O(m * n) -> cache + O(m + n) recursion depth.

    Note:
        - Without memoization each '*' branches in two -> exponential
          time and TLE.
        - Base cases compare INDICES with lengths (i == m), not the
          whole strings (not s).
        - Base case 2 must check ALL remaining chars of p, not just p[j]:
          "" vs "*a" -> False.
        - Use indices instead of slicing s[1:] / p[1:]: slices copy the
          strings on every call.
        - Recursion depth can reach m + n (up to ~4000 on LeetCode); a
          bottom-up DP table avoids recursion if the limit is a problem.
"""

from functools import cache


class Solution:
    def isMatch(self, s: str, p: str) -> bool:

        m, n = len(s), len(p)

        @cache
        def dfs(i: int, j: int) -> bool:
            if j == n:
                return i == m  # pattern exhausted: s must be exhausted too
            if i == m:
                return all(c == "*" for c in p[j:])  # only '*' can match ""

            if p[j] == "*":
                return dfs(i, j + 1) or dfs(i + 1, j)  # empty | consume one
            if p[j] == "?" or p[j] == s[i]:
                return dfs(i + 1, j + 1)
            return False

        return dfs(0, 0)


if __name__ == "__main__":
    sol = Solution()

    cases = (
        # LeetCode examples
        ("aa", "a", False),
        ("aa", "*", True),
        ("cb", "?a", False),
        # basic matches
        ("a", "a", True),  # caught base case 1 bug
        ("aa", "??", True),
        # empty strings
        ("", "", True),
        ("", "?", False),
        ("", "*", True),
        ("", "***", True),
        ("", "*a", False),  # caught base case 2 bug
        ("a", "", False),
        # stars
        ("aaa", "*?", True),
        ("av", "*a*", True),
        ("b", "*a*", False),
        ("adceb", "*a*b", True),
        ("acdcb", "a*c?b", False),
        ("abc", "a**c", True),  # consecutive stars
        ("abc", "abc*", True),  # trailing star matches empty
    )

    for s, p, expected in cases:
        assert sol.isMatch(s, p) == expected, f"{s!r} vs {p!r}"

    print("OK")
