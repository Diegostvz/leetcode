"""
LeetCode 67 - Add Binary (Medium)

Problem:
    Given two binary strings a and b (no leading zeros except "0" itself),
    return their sum as a binary string. 1 <= len(a), len(b) <= 10^4.

Approach 1 - Pad with zeros, add right to left

    1. Pad the shorter string with leading zeros so both have length n.
    2. Walk from the last bit to the first: carry, bit = divmod(a + b + carry, 2).
    3. Collect the bits in a list (least significant first), add a final
       "1" if a carry is left, and reverse when joining.

    Complexity (n = max(len(a), len(b))):
        Time:  O(n)
        Space: O(n) -> padded copy and the result.

Approach 2 - Two pointers, no padding

    Keep one index on each string, starting at their last bit. When an
    index runs out, that number contributes 0. Loop while there are bits
    left in either string OR a carry: the final carry comes out of the
    loop itself, no extra if needed.

    Complexity (n = max(len(a), len(b))):
        Time:  O(n)
        Space: O(n) -> the result only (no padded copy).

    Note:
        - Adding right to left produces the LEAST significant bit first:
          appending it to the end of a string builds the result reversed
          ("1010" + "1011" gave "11010" instead of "10101"). The example
          "11" + "1" -> "100" passed by luck.
        - Collect bits in a list and reverse once at the end: s = bit + s
          copies the whole string each time -> O(n^2).
        - Same carry pattern as LeetCode 43 (Multiply Strings) and 66
          (Plus One), with base 2 instead of 10.
        - bin(int(a, 2) + int(b, 2))[2:] solves it in one line, but relies
          on Python's unbounded ints: fine as a test reference only.
"""


class Solution:
    def addBinary(self, a: str, b: str) -> str:
        """Approach 1 - Pad with zeros, add right to left (submitted)."""
        carry = 0
        if len(a) <= len(b):
            a = "0" * (len(b) - len(a)) + a
        else:
            b = "0" * (len(a) - len(b)) + b

        bits = []
        for i in range(len(a) - 1, -1, -1):
            carry, bit = divmod(int(a[i]) + int(b[i]) + carry, 2)
            bits.append(str(bit))  # least significant first
        if carry:
            bits.append("1")

        return "".join(reversed(bits))

    def add_binary_two_pointers(self, a: str, b: str) -> str:
        """Approach 2 - Two pointers, no padding."""
        i, j = len(a) - 1, len(b) - 1
        carry = 0
        bits = []

        while i >= 0 or j >= 0 or carry:
            bit_a = int(a[i]) if i >= 0 else 0  # exhausted string adds 0
            bit_b = int(b[j]) if j >= 0 else 0
            carry, bit = divmod(bit_a + bit_b + carry, 2)
            bits.append(str(bit))
            i -= 1
            j -= 1

        return "".join(reversed(bits))


def reference(a: str, b: str) -> str:
    """Python ints as reference (tests only)."""
    return bin(int(a, 2) + int(b, 2))[2:]


if __name__ == "__main__":
    import random

    sol = Solution()
    methods = (sol.addBinary, sol.add_binary_two_pointers)

    cases = (
        ("11", "1", "100"),  # LeetCode example 1
        ("1010", "1011", "10101"),  # LeetCode example 2
        ("0", "0", "0"),
        ("1", "1", "10"),
        ("1111", "1", "10000"),  # carry through every bit
        ("100", "110010", "110110"),  # very different lengths
        ("1", "0", "1"),
        ("0", "101", "101"),
    )

    for method in methods:
        for a, b, expected in cases:
            result = method(a, b)
            assert result == expected, (method.__name__, a, b, result)

    def random_binary(max_len: int) -> str:
        n = random.randint(1, max_len)
        if n == 1:
            return random.choice("01")
        return "1" + "".join(random.choice("01") for _ in range(n - 1))

    # Random strings (up to the 10^4 limit) against Python ints
    for _ in range(1000):
        a, b = random_binary(60), random_binary(60)
        expected = reference(a, b)
        for method in methods:
            assert method(a, b) == expected, (method.__name__, a, b)

    a, b = "1" * 10_000, "1"  # longest carry chain at max size
    for method in methods:
        assert method(a, b) == "1" + "0" * 10_000, method.__name__

    print("OK")
