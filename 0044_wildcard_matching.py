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
        Time:  O(m * n) -> at most (m + 1) * (n + 1) states.
        Space: O(m * n) -> cache + O(m + n) recursion depth.

    Problem on LeetCode: with m, n up to 2000 the recursion depth reaches
    ~4000 (RecursionError) and the cache of millions of entries is slow
    and heavy -> fails. Approach 2 fixes both.

Approach 2 - Bottom-up DP table (submitted solution)

    Same states as Approach 1, but filled iteratively instead of by
    recursion: dp[i][j] = True if s[i:] matches p[j:].
    Table of size (m + 1) x (n + 1); row m / column n are the base cases.
    Fill from the bottom-right corner (i = m..0, j = n..0), because each
    cell depends only on cells to its right / below:
    - dp[m][n] = True                          (both empty)
    - dp[i][n] = False for i < m               (p empty, s not)
    - dp[m][j] = p[j] == '*' and dp[m][j + 1]  (only '*' left in p)
    - p[j] == '*':          dp[i][j] = dp[i][j + 1] or dp[i + 1][j]
    - p[j] in ('?', s[i]):  dp[i][j] = dp[i + 1][j + 1]
    - otherwise:            dp[i][j] = False
    The answer is dp[0][0].

    Complexity (m = len(s), n = len(p)):
        Time:  O(m * n) -> each cell computed once in O(1).
        Space: O(m * n) -> the table (can be reduced to O(n) keeping only
               rows i and i + 1, since row i only looks at row i + 1).

    Note:
        - Approach 2 is literally Approach 1's recursion turned into a
          table: same states (i, j), same base cases, same transitions.
          Recursion "asks" from (0, 0) downwards; the table "answers"
          from the base cases upwards.
        - Without memoization (Approach 1 without @cache) each '*'
          branches in two -> exponential time.
        - Base cases compare INDICES with lengths (i == m), not the
          whole strings (not s).
        - Base case "s exhausted" must check ALL remaining chars of p,
          not just p[j]: "" vs "*a" -> False. In the table this is the
          chain dp[m][j] = p[j] == '*' and dp[m][j + 1].
        - Use indices instead of slicing s[1:] / p[1:]: slices copy the
          strings on every call.
"""

from functools import cache


class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        """Approach 2 - Bottom-up DP table (submitted solution)."""
        m, n = len(s), len(p)

        # dp[i][j] = s[i:] matches p[j:]
        dp = [[False] * (n + 1) for _ in range(m + 1)]
        dp[m][n] = True  # both empty

        # last row: s exhausted -> only '*' can match the empty string
        for j in range(n - 1, -1, -1):
            dp[m][j] = p[j] == "*" and dp[m][j + 1]

        # fill the rest from bottom-right to top-left
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if p[j] == "*":
                    dp[i][j] = dp[i][j + 1] or dp[i + 1][j]  # empty | consume one
                elif p[j] == "?" or p[j] == s[i]:
                    dp[i][j] = dp[i + 1][j + 1]
                # else: stays False (mismatch)

        return dp[0][0]

    def is_match_memo(self, s: str, p: str) -> bool:
        """Approach 1 - Top-down recursion with memoization."""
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
    import time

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
        assert sol.isMatch(s, p) == expected, f"table: {s!r} vs {p!r}"
        assert sol.is_match_memo(s, p) == expected, f"memo: {s!r} vs {p!r}"

    # Stress test at LeetCode's max size (only the table version:
    # the recursive one hits the recursion limit here)
    s_big = "a" * 2000
    p_big = "*" + "a*" * 999 + "b"
    start = time.perf_counter()
    assert sol.isMatch(s_big, p_big) is False
    print(f"max-size case: {time.perf_counter() - start:.2f} s")

    print("OK")
