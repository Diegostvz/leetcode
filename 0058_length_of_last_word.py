"""
LeetCode 58 - Length Of Last Word (Easy)

Problem:
    Given a string s consisting of words and spaces, return the length of
    the last word in the string. A word is a maximal substring of
    non-space characters. s contains at least one word.

Approach 1 - Scan backwards from the end

    1. Start at the last index and skip the trailing spaces.
    2. Count characters going left until a space or the start of the
       string.

    Complexity:
        Time:  O(n) -> at worst the whole string is scanned once.
        Space: O(1) -> two variables.

    Note:
        - Guard with i >= 0: in Python s[-1] is the LAST character, not an
          error, so without the guard a word starting at index 0 ("Hello")
          makes the loop wrap around and count again.
        - Tests need assert: a bare comparison (x == 5) is computed and
          thrown away, so wrong expected values go unnoticed.
        - Avoid l as a variable name (looks like 1 / I, PEP 8 E741).
        - One-liner: len(s.split()[-1]); split() with no arguments ignores
          any run of spaces. More readable but O(n) extra space.
"""


class Solution:
    def lengthOfLastWord(self, s: str) -> int:

        i = len(s) - 1
        length = 0

        while i >= 0 and s[i] == " ":  # skip trailing spaces
            i -= 1

        while i >= 0 and s[i] != " ":  # count the last word
            length += 1
            i -= 1

        return length


if __name__ == "__main__":
    sol = Solution()

    cases = (
        ("Hello World", 5),  # LeetCode example 1
        ("   fly me   to   the moon  ", 4),  # LeetCode example 2
        ("luffy is still joyboy", 6),  # LeetCode example 3
        (" a ", 1),
        ("Lets write a long word: abcdefghijklmnopqrstuvwxyz", 26),
        ("Hello", 5),  # single word starting at index 0
        ("a", 1),
        ("day   ", 3),  # trailing spaces only
        ("   b", 1),  # leading spaces only
    )

    for s, expected in cases:
        assert sol.lengthOfLastWord(s) == expected, f"{s!r}"
        assert sol.lengthOfLastWord(s) == len(s.split()[-1]), f"ref: {s!r}"

    print("OK")
