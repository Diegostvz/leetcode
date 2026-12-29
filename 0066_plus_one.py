"""
LeetCode 66 - Plus One (Easy)

Problem:
    A large integer is given as a list of its digits, most significant
    first, with no leading zeros. Add one to it and return the resulting
    list of digits. (1 <= len(digits) <= 100.)

Approach 1 - Add from the right, stop when there is no carry

    Walk the digits from the last one:
    - digit < 9 -> add 1 and return: no carry, the rest does not change.
    - digit == 9 -> it becomes 0 and the carry moves one place left.
    If the loop ends, every digit was 9 (now all 0): put a 1 in front.
    Reaching the next iteration already MEANS there is a carry, so no carry
    variable is needed.

    Complexity:
        Time:  O(n) worst case (all 9s); usually only the last digit changes.
        Space: O(1) extra, except the all-9s case, which needs a new list.

Approach 2 - Convert to an integer and back

    Build the number from its digits, add 1 and split str(number + 1) back
    into digits.

    Complexity:
        Time:  O(n^2) in the worst case -> 10 ** k and big-int arithmetic on
               up to 100 digits (fast in practice).
        Space: O(n)

    Note:
        - Approach 2 only works because Python ints have no size limit: with
          100 digits it would overflow in C++ / Java. Not valid in an
          interview; useful as a reference in the tests.
        - A deque is never equal to a list (deque([1, 0]) != [1, 0]): to add
          a digit in front just return [1] + digits.
        - Approach 1 modifies the input list in place (allowed by LeetCode):
          pass a copy in the tests so one method can't affect another.
        - No need for digits[::-1]: loop the indices backwards with
          range(n - 1, -1, -1).
        - Don't name a variable input: it hides the built-in input().
"""


class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        """Approach 1 - Add from the right, stop at no carry (submitted)."""
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits  # no carry: done
            digits[i] = 0  # 9 -> 0, carry to the left
        return [1] + digits  # all were 9

    def plus_one_int(self, digits: list[int]) -> list[int]:
        """Approach 2 - Convert to an integer and back."""
        n = len(digits)
        number = sum(digit * 10 ** (n - i - 1) for i, digit in enumerate(digits))
        return [int(ch) for ch in str(number + 1)]


if __name__ == "__main__":
    import random

    sol = Solution()
    methods = (sol.plusOne, sol.plus_one_int)

    cases = (
        ([1, 2, 3], [1, 2, 4]),  # LeetCode example 1
        ([4, 3, 2, 1], [4, 3, 2, 2]),  # LeetCode example 2
        ([9], [1, 0]),  # LeetCode example 3
        ([0], [1]),
        ([9, 9], [1, 0, 0]),
        ([9, 9, 9, 9], [1, 0, 0, 0, 0]),  # all 9s: new digit in front
        ([1, 9, 8], [1, 9, 9]),  # a 9 in the middle is not affected
        ([1, 9, 9], [2, 0, 0]),  # carry stops before the first digit
        ([8, 9, 9, 9], [9, 0, 0, 0]),
    )

    for method in methods:
        for digits, expected in cases:
            result = method(digits.copy())
            assert result == expected, (method.__name__, digits, result)

    # Random numbers (up to 100 digits) against Python's int
    for _ in range(1000):
        n = random.randint(1, 100)
        digits = [random.randint(1, 9)] + [random.randint(0, 9) for _ in range(n - 1)]
        if random.random() < 0.3:  # force long runs of trailing 9s
            k = random.randint(0, n)
            digits = digits[: n - k] + [9] * k
            if not digits or digits[0] == 0:
                digits = [9] * n
        expected = [int(ch) for ch in str(int("".join(map(str, digits))) + 1)]
        for method in methods:
            assert method(digits.copy()) == expected, (method.__name__, digits)

    print("OK")
