"""
LeetCode 49 - Group Anagrams (Medium)

Problem:
    Given an array of strings strs, group the anagrams together. An
    anagram is a word formed by rearranging the letters of another word,
    using all the original letters exactly once. The answer may be
    returned in any order.

Approach 1 - Hash map keyed by a signature (sorted word)

    Give every word a "signature" that is identical for all its anagrams,
    and group words by signature with a dictionary:
    - Signature: "".join(sorted(word)) -> "eat", "tea", "ate" -> "aet".
    - groups: signature -> list of words (defaultdict(list) creates the
      empty list the first time a signature appears).
    - Answer: list(groups.values()).

    Complexity (n = number of words, k = max word length):
        Time:  O(n * k log k) -> sorting each word.
        Space: O(n * k) -> the dictionary stores every word.

    Note:
        - Comparing every word with every other one (Counter == Counter)
          is O(n^2 * k) -> TLE. The hash map processes each word once.
        - Dictionary keys must be hashable: sorted(word) is a list (not
          hashable) -> join it into a string or convert it to a tuple.
        - list(groups.values()) with parentheses; list[...] with brackets
          is a type annotation, not a call.
        - Never remove items from a list while iterating it by index.
        - O(k) signature without sorting: a tuple with the count of each
          of the 26 letters -> O(n * k) time.
"""

from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = defaultdict(list)  # signature -> words
        for word in strs:
            key = "".join(sorted(word))  # signature: same for all anagrams
            groups[key].append(word)
        return list(groups.values())


def normalize(groups: list[list[str]]) -> list[list[str]]:
    """Sort words inside each group and the groups themselves."""
    return sorted(sorted(g) for g in groups)


if __name__ == "__main__":
    sol = Solution()

    cases = (
        (
            ["eat", "tea", "tan", "ate", "nat", "bat"],
            [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]],
        ),
        ([""], [[""]]),
        (["a"], [["a"]]),
        (["abc", "def"], [["abc"], ["def"]]),  # no anagrams: one group each
        (["a", "a"], [["a", "a"]]),  # repeated words go to the same group
        (["", "b", ""], [["", ""], ["b"]]),
        (["ab", "ba", "abc"], [["ab", "ba"], ["abc"]]),  # same letters, other length
    )

    for strs, expected in cases:
        result = sol.groupAnagrams(strs)
        assert normalize(result) == normalize(expected), f"{strs}"

    print("OK")
