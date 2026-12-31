"""
LeetCode 68 - Text Justification (Hard)

Problem:
    Given a list of words and a width maxWidth, format the text so every
    line has exactly maxWidth characters and is fully justified:
    - Pack as many words as possible in each line (greedy), keeping order,
      with at least one space between words.
    - Distribute the extra spaces as evenly as possible between words; if
      they don't divide evenly, the LEFT gaps get one more space.
    - A line with a single word is left-justified (padded on the right).
    - The LAST line is left-justified: one space between words, padded on
      the right.
    Every word fits in a line (len(word) <= maxWidth).

Approach 1 - Greedy packing + justify each line

    Two separate steps, which makes the problem manageable:

    1. Pack: starting at word i, keep adding words while
           letters + len(next word) + (number of words in the line) <= maxWidth
       (the number of words already in the line is the minimum number of
       single spaces needed before the next word).

    2. Justify the line [i, j):
       - Last line, or only one word -> words joined by one space, then pad
         with spaces on the right up to maxWidth.
       - Otherwise:
             gaps   = number of words - 1
             spaces = maxWidth - letters
             base, extra = divmod(spaces, gaps)
         Every gap gets `base` spaces and the first `extra` gaps get one
         more (left gaps first).

    Complexity (N = total characters of all words, L = number of lines):
        Time:  O(N + L * maxWidth) -> each word is packed once and every
               output character is written once.
        Space: O(maxWidth) extra for the line being built (output not counted).

    Note:
        - Split the problem in two: deciding WHICH words go in each line
          and HOW to space them are independent steps.
        - The packing check must count the minimum spaces: a line of k words
          needs k - 1 spaces, so adding word k + 1 needs k of them.
        - divmod(spaces, gaps) gives the even part and the remainder; the
          remainder goes to the leftmost gaps.
        - Watch the two special cases (single word, last line): with one
          word there are 0 gaps, so the normal formula would divide by zero.
        - Timebox: if an approach is still not working after ~40 minutes,
          ask for a hint instead of spending hours on it.
"""


class Solution:
    def fullJustify(self, words: list[str], maxWidth: int) -> list[str]:
        lines = []
        i, n = 0, len(words)

        while i < n:
            # 1. Pack: find the words [i, j) that fit in this line
            j = i + 1
            letters = len(words[i])
            while j < n and letters + len(words[j]) + (j - i) <= maxWidth:
                letters += len(words[j])
                j += 1

            line_words = words[i:j]
            gaps = j - i - 1

            # 2. Justify
            if j == n or gaps == 0:
                # last line or single word: left-justified
                line = " ".join(line_words)
                line += " " * (maxWidth - len(line))
            else:
                base, extra = divmod(maxWidth - letters, gaps)
                parts = []
                for k, word in enumerate(line_words[:-1]):
                    parts.append(word)
                    parts.append(" " * (base + (1 if k < extra else 0)))
                parts.append(line_words[-1])
                line = "".join(parts)

            lines.append(line)
            i = j

        return lines


def check_properties(words: list[str], max_width: int, lines: list[str]) -> None:
    """Independent checks of the rules (tests only)."""
    # every line has exactly max_width characters
    assert all(len(line) == max_width for line in lines), "wrong width"
    # same words, same order
    assert [w for line in lines for w in line.split()] == words, "words changed"

    for idx, line in enumerate(lines):
        line_words = line.split()
        is_last = idx == len(lines) - 1
        if is_last or len(line_words) == 1:
            # left-justified: single spaces, padding only on the right
            assert line.rstrip() == " ".join(line_words), "not left-justified"
        else:
            # starts and ends with a word
            assert line[0] != " " and line[-1] != " ", "padding at the edge"
            # gaps differ by at most 1 and bigger ones are on the left
            gaps = [len(g) for g in _gaps(line)]
            assert max(gaps) - min(gaps) <= 1, "uneven spaces"
            assert gaps == sorted(gaps, reverse=True), "extra spaces not on the left"
        # greedy: the next word would not fit in this line
        if not is_last:
            next_word = lines[idx + 1].split()[0]
            needed = sum(map(len, line_words)) + len(line_words) + len(next_word)
            assert needed > max_width, "line not greedy"


def _gaps(line: str) -> list[str]:
    """Runs of spaces between words in a line."""
    gaps, current = [], ""
    for ch in line.strip():
        if ch == " ":
            current += ch
        elif current:
            gaps.append(current)
            current = ""
    return gaps


if __name__ == "__main__":
    import random
    import string

    sol = Solution()

    cases = (
        (
            ["This", "is", "an", "example", "of", "text", "justification."],
            16,
            ["This    is    an", "example  of text", "justification.  "],
        ),  # LeetCode example 1
        (
            ["What", "must", "be", "acknowledgment", "shall", "be"],
            16,
            ["What   must   be", "acknowledgment  ", "shall be        "],
        ),  # LeetCode example 2: single-word line in the middle
        (
            [
                "Science",
                "is",
                "what",
                "we",
                "understand",
                "well",
                "enough",
                "to",
                "explain",
                "to",
                "a",
                "computer.",
                "Art",
                "is",
                "everything",
                "else",
                "we",
                "do",
            ],
            20,
            [
                "Science  is  what we",
                "understand      well",
                "enough to explain to",
                "a  computer.  Art is",
                "everything  else  we",
                "do                  ",
            ],
        ),  # LeetCode example 3: uneven gaps, extra on the left
        (["a"], 1, ["a"]),
        (["a", "b"], 1, ["a", "b"]),
        (["hello"], 8, ["hello   "]),
        (["a", "b", "c", "d"], 3, ["a b", "c d"]),
        (["ab", "c", "d"], 6, ["ab c d"]),  # everything fits in the last line
    )

    for words, width, expected in cases:
        result = sol.fullJustify(words, width)
        assert result == expected, (words, width, result)
        check_properties(words, width, result)

    # Random texts: check every rule independently
    for _ in range(2000):
        width = random.randint(1, 25)
        words = [
            "".join(
                random.choice(string.ascii_lowercase)
                for _ in range(random.randint(1, width))
            )
            for _ in range(random.randint(1, 15))
        ]
        check_properties(words, width, sol.fullJustify(words, width))

    print("OK")
