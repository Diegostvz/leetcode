"""
LeetCode 43 - Multiply Strings (Medium)

Problem:
    Given two non-negative integers num1 and num2 represented as strings,
    return their product, also as a string. Built-in BigInteger libraries
    and converting the inputs directly to integers are not allowed.

Approach 1 - Schoolbook multiplication on reversed digits

    1. Reverse both strings so index 0 is the units digit.
    2. The product has at most n + m digits: result = [0] * (n + m),
       also stored reversed (little-endian).
    3. digit1[i] * digit2[j] lands on position i + j (units) and carries
       into i + j + 1. Add what is already at i + j before splitting:
           mul = d1 * d2 + result[i + j]
           result[i + j]      = mul % 10
           result[i + j + 1] += mul // 10
    4. Strip the extra zeros from the END (they are the leading zeros of
       the reversed number), keeping at least one digit, then reverse
       and join into a string.

    Complexity (n = len(num1), m = len(num2)):
        Time:  O(n * m) -> every pair of digits is multiplied once.
        Space: O(n + m) -> result array.

    Note:
        - Digit value without int(): ord(c) - ord("0").
        - Add the existing result[i + j] BEFORE splitting into % 10 and
          // 10, otherwise positions can exceed 9 ("99" * "99").
        - Reversing makes zero stripping a cheap pop() from the end
          instead of an O(n) pop(0).
        - len(result) > 1 in the strip loop handles "0" * x -> "0"
          without a special case.
"""


class Solution:
    def multiply(self, num1: str, num2: str) -> str:

        rnum1 = num1[::-1]  # units digit first
        rnum2 = num2[::-1]

        n = len(rnum1)
        m = len(rnum2)

        result = [0] * (n + m)  # reversed digits of the product

        for j in range(m):
            d2 = ord(rnum2[j]) - ord("0")
            for i in range(n):
                d1 = ord(rnum1[i]) - ord("0")
                mul = d1 * d2 + result[i + j]
                result[i + j] = mul % 10  # units stay here
                result[i + j + 1] += mul // 10  # carry to the next position

        # strip leading zeros (at the end, since reversed), keep at least one
        while len(result) > 1 and result[-1] == 0:
            result.pop()

        return "".join(str(d) for d in reversed(result))


if __name__ == "__main__":
    import random

    sol = Solution()

    cases = (
        ("2", "3", "6"),
        ("123", "456", "56088"),
        ("123", "45", "5535"),
        ("99", "99", "9801"),  # carry propagation
        ("0", "52", "0"),  # zero
        ("52", "0", "0"),
        ("0", "0", "0"),
        ("1", "999", "999"),
        ("999", "999", "998001"),
    )

    for num1, num2, expected in cases:
        assert sol.multiply(num1, num2) == expected, f"{num1} * {num2}"

    # Random check against Python's int (only allowed in the tests)
    for _ in range(1000):
        a = str(random.randint(0, 10**30))
        b = str(random.randint(0, 10**30))
        assert sol.multiply(a, b) == str(int(a) * int(b)), f"{a} * {b}"

    print("OK")
