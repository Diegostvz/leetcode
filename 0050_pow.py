"""
LeetCode 50 - Pow(x, n) (Medium)

Problem:


Approach 1 -



    Complexity:
        Time:  O(n)
        Space: O(1)

    Note:

Approach 2 -



    Complexity:
        Time:  O(log n)
        Space: O(1)

    Note:

"""

import math


class Solution:
    def myPow_first_approach(self, x: float, n: int) -> float:

        if n == 0:
            return 1
        elif n < 0:
            x = 1 / x
            n = abs(n)

        result = x
        for _ in range(n - 1):
            result *= x
        return result

    def myPow(self, x: float, n: int) -> float:
        if n < 0:
            x, n = 1 / x, -n

        result = 1.0
        while n > 0:
            if n % 2 == 1:  # odd: take one x into the result
                result *= x
            x = x * x  # square the base
            n = n // 2  # halve the exponent
        return result


if __name__ == "__main__":
    sol = Solution()
    tol = 1e-6
    assert math.isclose(sol.myPow(2.0000, 10), 1024.00000, rel_tol=tol)
    assert math.isclose(sol.myPow(2.1000, 3), 9.26100, rel_tol=tol)
    assert math.isclose(sol.myPow(2.0000, 1), 2.0000, rel_tol=tol)
    assert math.isclose(sol.myPow(2.0000, -2), 0.25000, rel_tol=tol)
    assert math.isclose(sol.myPow(2.0000, 0), 1.0000, rel_tol=tol)
    assert math.isclose(
        sol.myPow(1.0000001, 2**31 - 1), 1.0000001 ** (2**31 - 1), rel_tol=tol
    )
    assert math.isclose(sol.myPow(2.0, -(2**31)), 0.00000, rel_tol=tol)
    assert math.isclose(sol.myPow(-2.0, 3), -8.00000, rel_tol=tol)

    print("OK")
