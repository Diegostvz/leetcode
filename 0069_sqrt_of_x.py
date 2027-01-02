"""
LeetCode 69 - Sqrt(x) (Easy)

Problem:
    Given a non-negative integer x (0 <= x <= 2^31 - 1), return the square
    root of x rounded DOWN to the nearest integer, without using any
    built-in exponent function or operator (no x ** 0.5, no math.sqrt).

Approach 1 - Binary search for the largest m with m * m <= x

    The condition m * m <= x is monotone in m: true up to floor(sqrt(x)),
    false afterwards. Binary search on [0, x]:
    - mid * mid <= x -> mid works, look for a bigger one: lo = mid + 1.
    - otherwise      -> mid is too big:                    hi = mid - 1.
    Invariant: everything left of lo satisfies m * m <= x, everything right
    of hi does not. When the loop ends hi = lo - 1, so hi is the LAST value
    that satisfies it -> return hi.

    Complexity:
        Time:  O(log x) -> about 31 iterations at most.
        Space: O(1)

Approach 2 - Newton's method (integer version)

    sqrt(x) is the zero of f(m) = m^2 - x. Newton's step
        m <- m - f(m) / f'(m) = (m + x / m) / 2
    done with integer division: m <- (m + x // m) // 2.
    Start at m = x and iterate while m * m > x.
    By the AM-GM inequality, (m + x/m) / 2 >= sqrt(x), and flooring keeps
    the iterate >= floor(sqrt(x)); every step strictly decreases m while
    m * m > x, so it stops exactly at floor(sqrt(x)).

    Complexity:
        Time:  O(log x) -> quadratic convergence near the root (far from it,
               each step roughly halves m).
        Space: O(1)

    Note:
        - A linear scan (for cand in range(x // 2, 0, -1)) is O(x): about a
          billion iterations for x = 2^31 - 1 -> TLE. It was also wrong for
          x = 1 (empty range).
        - With while lo <= hi, always discard mid: lo = mid + 1 / hi = mid - 1.
          lo = mid or hi = mid never shrinks the interval -> infinite loop
          (same bug as in LeetCode 33).
        - Same "which pointer holds the answer" reasoning as LeetCode 35:
          there lo is the insertion point, here hi is the floor.
        - Python ints don't overflow; in C++ / Java compare mid <= x / mid
          instead of mid * mid <= x.
        - math.isqrt(x) gives the exact answer: use it only as a test
          reference.
"""


class Solution:
    def mySqrt(self, x: int) -> int:
        """Approach 1 - Binary search (submitted solution)."""
        lo, hi = 0, x
        while lo <= hi:
            mid = (lo + hi) // 2
            if mid * mid <= x:
                lo = mid + 1  # mid works: look for a bigger one
            else:
                hi = mid - 1  # mid too big: look smaller
        return hi  # last value with m * m <= x

    def my_sqrt_newton(self, x: int) -> int:
        """Approach 2 - Newton's method with integer division."""
        m = x
        while m * m > x:
            m = (m + x // m) // 2  # Newton step for m^2 - x = 0
        return m


if __name__ == "__main__":
    import math
    import random

    sol = Solution()
    methods = (sol.mySqrt, sol.my_sqrt_newton)

    cases = (
        (4, 2),  # LeetCode example 1
        (8, 2),  # LeetCode example 2: rounded down
        (0, 0),
        (1, 1),
        (2, 1),
        (3, 1),
        (9, 3),
        (2**31 - 1, 46340),  # maximum input
        (46340**2, 46340),  # large perfect square
        (46341**2 - 1, 46340),  # just below the next square
    )

    for method in methods:
        for x, expected in cases:
            assert method(x) == expected, (method.__name__, x)

    # Every x up to 10^4 and random large ones against math.isqrt
    for x in list(range(10_001)) + [
        random.randint(0, 2**31 - 1) for _ in range(10_000)
    ]:
        expected = math.isqrt(x)
        for method in methods:
            assert method(x) == expected, (method.__name__, x)

    print("OK")
