"""
LeetCode 60 - Permutation Sequence (Hard)

Problem:
    The set [1, 2, ..., n] has n! unique permutations. Listed in
    lexicographic order, return the k-th permutation as a string
    (1 <= n <= 9, 1 <= k <= n!).

Approach 1 - Build the answer digit by digit (factorial number system)

    Generating all n! permutations to pick one is wasteful. Instead, think
    in blocks: permutations starting with the same digit form a block of
    (n - 1)! consecutive permutations. With n = 4:
        1 _ _ _ -> 1..6,  2 _ _ _ -> 7..12,  3 _ _ _ -> 13..18,  4 _ _ _ -> 19..24
    1. k -= 1 to count from 0 (so integer division gives a 0-based index).
    2. The first digit is available[k // (n - 1)!]; remove it.
    3. Keep the position inside that block: k = k % (n - 1)!.
    4. Repeat with the remaining digits and blocks of size (n - 2)!, ...
    Example n = 4, k = 9 -> k = 8:
        [1,2,3,4]: 8 // 6 = 1 -> '2', k = 2
        [1,3,4]:   2 // 2 = 1 -> '3', k = 0
        [1,4]:     0 // 1 = 0 -> '1', k = 0
        [4]:                     '4'          -> "2314"

    Complexity:
        Time:  O(n^2) -> n steps, each list.pop(index) is O(n).
               (vs O(n! * n) generating every permutation.)
        Space: O(n) -> available digits and the result.

    Note:
        - Subtract 1 from k ONCE, before the loop; inside the loop k is
          already 0-based (subtracting again shifts every index).
        - Use digits.pop(index): it returns the digit AND removes it, so it
          can't be chosen twice.
        - Block sizes go (n - 1)!, (n - 2)!, ..., 0! = 1: divide the
          factorial by the number of digits left instead of recomputing it.
        - Same idea as writing a number in a mixed base whose place values
          are factorials (factorial number system / Lehmer code).
"""

import math


class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        digits = [str(d) for d in range(1, n + 1)]  # available digits
        fact = math.factorial(n - 1)  # current block size
        k -= 1  # count from 0
        result = []

        for remaining in range(n - 1, -1, -1):
            index = k // fact  # which block
            result.append(digits.pop(index))  # take that digit and remove it
            k = k % fact  # position inside the block
            if remaining > 0:
                fact //= remaining  # next block size: (remaining - 1)!

        return "".join(result)


if __name__ == "__main__":
    import itertools

    sol = Solution()

    assert sol.getPermutation(3, 3) == "213"  # LeetCode example 1
    assert sol.getPermutation(4, 9) == "2314"  # LeetCode example 2
    assert sol.getPermutation(3, 1) == "123"  # LeetCode example 3
    assert sol.getPermutation(1, 1) == "1"
    assert sol.getPermutation(9, 1) == "123456789"  # first of the largest n
    assert sol.getPermutation(9, math.factorial(9)) == "987654321"  # last one

    # Every k for n = 1..8 against itertools (lexicographic order)
    for n in range(1, 9):
        perms = ["".join(p) for p in itertools.permutations("123456789"[:n])]
        for k, expected in enumerate(perms, start=1):
            assert sol.getPermutation(n, k) == expected, f"n={n}, k={k}"

    print("OK")
