"""
LeetCode 65 - Valid Number (Hard)

Problem:
    Given a string s, return True if it is a valid number. The grammar is:

        number  = base [ (e|E) integer ]
        base    = integer | decimal
        integer = [sign] digits
        decimal = [sign] ( digits "." [digits]  |  "." digits )

    sign is "+" or "-"; digits is one or more of 0-9. s contains only
    letters, digits, "+", "-" and ".".
    Valid:   "2", "0089", "-0.1", "+3.14", "4.", "-.9", "2e10", "-90E3",
             "3e+7", "+6e-1", "53.5e93", "-123.456e789"
    Invalid: "abc", "1a", "1e", "e3", "99e2.5", "--6", "-+3", "95a54e53"

Approach 1 - Split by the grammar (one helper per rule)

    1. Lower-case s so "E" and "e" are the same.
    2. More than one "e" -> invalid.
    3. One "e": split into base and exponent. base must be an integer or a
       decimal, the exponent must be an integer.
    4. No "e": s must be an integer or a decimal.
    Helpers:
    - is_digits(t): non-empty and only 0-9.
    - is_integer(t): optional sign + digits.
    - is_decimal(t): optional sign, exactly one ".", each side digits OR
      empty, but not both sides empty ("." alone is not a number).

    Complexity:
        Time:  O(n)
        Space: O(n) -> slices and split create new strings.

Approach 2 - Single pass with three flags (expected in interviews)

    Walk the string once remembering what has been seen so far:
    - seen_digit: a digit in the CURRENT part (base, or exponent after "e").
    - seen_dot:   a "." has appeared.
    - seen_exp:   an "e" / "E" has appeared.
    For each character:
    - digit -> seen_digit = True.
    - sign  -> only allowed at the very start or right after an "e".
    - e / E -> not allowed twice, and the base must have a digit; then
               seen_exp = True and seen_digit = False (the exponent needs
               its own digits: "1e" is invalid).
    - "."   -> not allowed twice, nor after the "e" (exponent is integer).
    - other -> invalid.
    At the end the string is valid only if seen_digit is True: this
    rejects ".", "+", "1e" and "1e+".

    Complexity:
        Time:  O(n) -> single pass.
        Space: O(1) -> three booleans.

    Note:
        - Split by "e" FIRST, then validate each part: the exponent is not
          a property of integers or decimals.
        - is_digits("") is False: that alone rejects ".", "+" and "1e".
        - In a decimal each side must be digits OR empty. Checking only
          "one side is digits" with `or` lets garbage through on the
          other side ("--1.1", "1.-5").
        - x in [tuple1, tuple2] compares x with the TUPLES, not with their
          elements.
        - Do not use str.isdigit(): it accepts characters like "²".
        - Strings have no .copy() (they are immutable, no copy is needed).
        - Helper functions defined inside a class are methods: other
          methods can't call them by bare name (NameError). Put them at
          module level, or call them with self. and a self parameter.
        - float(s) is NOT a valid reference: it accepts "inf", "nan",
          " 1 " and "1_000".
"""

DIGITS = set("0123456789")


def is_digits(t: str) -> bool:
    """Non-empty and made only of 0-9."""
    return t != "" and all(ch in DIGITS for ch in t)


def is_integer(t: str) -> bool:
    """Optional sign followed by digits."""
    if t and t[0] in "+-":
        t = t[1:]
    return is_digits(t)


def is_decimal(t: str) -> bool:
    """Optional sign, one dot, digits on at least one side, nothing else."""
    if t and t[0] in "+-":
        t = t[1:]
    if t.count(".") != 1:
        return False
    left, right = t.split(".")
    left_ok = left == "" or is_digits(left)
    right_ok = right == "" or is_digits(right)
    return left_ok and right_ok and (left != "" or right != "")


class Solution:
    def isNumber(self, s: str) -> bool:
        """Approach 2 - Single pass with three flags (submitted solution)."""
        seen_digit = seen_dot = seen_exp = False

        for i, ch in enumerate(s):
            if ch in DIGITS:
                seen_digit = True
            elif ch in "+-":
                if i > 0 and s[i - 1] not in "eE":
                    return False  # sign only at the start or right after e
            elif ch in "eE":
                if seen_exp or not seen_digit:
                    return False  # second e, or no digits before it
                seen_exp = True
                seen_digit = False  # the exponent needs its own digits
            elif ch == ".":
                if seen_dot or seen_exp:
                    return False  # second dot, or dot in the exponent
                seen_dot = True
            else:
                return False  # any other character

        return seen_digit

    def is_number_grammar(self, s: str) -> bool:
        """Approach 1 - Split by the grammar (one helper per rule)."""
        s = s.lower()  # "E" -> "e"
        n_e = s.count("e")
        if n_e > 1:
            return False
        if n_e == 1:
            base, exp = s.split("e")
            return (is_integer(base) or is_decimal(base)) and is_integer(exp)
        return is_integer(s) or is_decimal(s)


if __name__ == "__main__":
    import itertools
    import random
    import re

    sol = Solution()
    methods = (sol.isNumber, sol.is_number_grammar)

    valid = (
        # LeetCode statement
        "2",
        "0089",
        "-0.1",
        "+3.14",
        "4.",
        "-.9",
        "2e10",
        "-90E3",
        "3e+7",
        "+6e-1",
        "53.5e93",
        "-123.456e789",
        # own cases
        "0",
        "1.",
        ".1",
        "1.1",
        "-1",
        "-.1",
        "1e-5",
        "1.5e3",
        "+.8",
        "46.e3",
        ".2e81",
        "1E5",
    )
    invalid = (
        # LeetCode statement
        "abc",
        "1a",
        "1e",
        "e3",
        "99e2.5",
        "--6",
        "-+3",
        "95a54e53",
        # own cases
        "-+1.",
        "--1.1",
        ".",
        "e",
        "1e1.5",
        "1.-5",
        "+",
        "-",
        "+.",
        ".e1",
        "1e+",
        "1e5e5",
        "1..2",
        "1.2.3",
        "1+2",
        "4e+-5",
        " 1",
        "",
        "inf",
        "nan",
    )
    cases = [(s, True) for s in valid] + [(s, False) for s in invalid]

    for method in methods:
        failed = [(s, expected) for s, expected in cases if method(s) != expected]
        assert not failed, (method.__name__, failed)

    # Reference: the grammar as a regular expression (tests only)
    pattern = re.compile(r"[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?")

    def reference(s: str) -> bool:
        return pattern.fullmatch(s) is not None

    # Every string up to length 5 over the relevant alphabet
    alphabet = "01+-.eE"
    for length in range(1, 6):
        for chars in itertools.product(alphabet, repeat=length):
            s = "".join(chars)
            expected = reference(s)
            for method in methods:
                assert method(s) == expected, (method.__name__, s)

    # Random longer strings
    for _ in range(5000):
        s = "".join(
            random.choice("0123456789+-.eEa") for _ in range(random.randint(1, 12))
        )
        expected = reference(s)
        for method in methods:
            assert method(s) == expected, (method.__name__, s)

    print("OK")
