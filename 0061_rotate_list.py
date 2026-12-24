"""
LeetCode 61 - Rotate List (Medium)

Problem:
    Given the head of a linked list, rotate the list to the right by k
    places (the last k nodes move to the front, in order).
    0 <= number of nodes <= 500, 0 <= k <= 2 * 10^9.

Approach 1 - Cut and join (three passes)

    1. Count the nodes (length).
    2. k %= length: rotating by length gives the same list, so only the
       remainder matters. If the list is empty or k == 0, return head.
    3. Walk length - k nodes from a dummy to reach the node BEFORE the new
       head (same trick as LeetCode 19). Cut there: the second part becomes
       the new start.
    4. Walk the new start to its last node and attach the old head after it.

    Complexity (L = number of nodes):
        Time:  O(L) -> three linear passes.
        Space: O(1)

Approach 2 - Close the list into a ring, then cut (two passes)

    1. Count the nodes and keep the last one (tail) in the same pass.
    2. k %= length; if k == 0 there is nothing to do.
    3. tail.next = head: the list becomes a circle.
    4. The new tail is length - k - 1 steps after head; the new head is the
       node after it. Cut the ring there (new_tail.next = None).
    No dummy and no second search for the end: the old tail is already
    known from the counting pass.

    Complexity (L = number of nodes):
        Time:  O(L) -> two linear passes.
        Space: O(1)

    Note:
        - k can be up to 2 * 10^9: never simulate one rotation at a time,
          reduce it with k %= length first.
        - Without the k == 0 check the cut lands on None and the list is
          lost; without the empty-list check, % length divides by zero.
        - Walking to the last node: while curr.next stops AT it;
          while curr goes past it to None.
        - Every while loop must change something that ends it: the first
          attempt looped forever because curr never advanced.
"""


class ListNode:
    """LeetCode provides this definition; needed here to run locally."""

    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        """Approach 2 - Ring, then cut (submitted solution)."""
        if head is None:
            return head  # empty list

        # First pass: count the nodes and keep the tail
        length = 1
        tail = head
        while tail.next:
            tail = tail.next
            length += 1

        k %= length
        if k == 0:
            return head  # rotating by a multiple of length changes nothing

        tail.next = head  # close the ring

        # Second pass: new tail is length - k - 1 steps after head
        new_tail = head
        for _ in range(length - k - 1):
            new_tail = new_tail.next

        new_head = new_tail.next
        new_tail.next = None  # cut the ring
        return new_head

    def rotate_right_cut_and_join(
        self, head: ListNode | None, k: int
    ) -> ListNode | None:
        """Approach 1 - Cut and join (three passes)."""
        dummy = ListNode(0, head)

        # First pass: count the nodes
        length = 0
        current = head
        while current:
            length += 1
            current = current.next

        if length == 0:
            return head  # empty list
        k %= length
        if k == 0:
            return head  # rotating by a multiple of length changes nothing

        # Second pass: stop at the node BEFORE the new head
        prev = dummy
        for _ in range(length - k):
            prev = prev.next

        dummy.next = prev.next  # attach the dummy to the new start
        prev.next = None  # cut the end

        # Third pass: walk to the end of the new start and join the old head
        curr = dummy.next
        while curr.next:  # stop AT the last node, not after it
            curr = curr.next
        curr.next = head

        return dummy.next


def build_list(values: list[int]) -> ListNode | None:
    """Build a linked list from a Python list (test helper)."""
    dummy = ListNode()
    current = dummy
    for v in values:
        current.next = ListNode(v)
        current = current.next
    return dummy.next


def to_list(head: ListNode | None) -> list[int]:
    """Convert a linked list back to a Python list (test helper)."""
    values = []
    while head:
        values.append(head.val)
        head = head.next
        if len(values) > 1000:  # guard: a ring left closed would loop forever
            raise RuntimeError("list did not end: cycle left in the result")
    return values


def rotate_reference(values: list[int], k: int) -> list[int]:
    """Python list rotation used as reference in the tests."""
    if not values:
        return []
    k %= len(values)
    return values[-k:] + values[:-k] if k else values.copy()


if __name__ == "__main__":
    import random

    sol = Solution()
    methods = (sol.rotateRight, sol.rotate_right_cut_and_join)

    test_cases = [
        ([1, 2, 3, 4, 5], 2, [4, 5, 1, 2, 3]),  # LeetCode example 1
        ([0, 1, 2], 4, [2, 0, 1]),  # LeetCode example 2: k > length
        ([1], 1, [1]),  # one element
        ([], 3, []),  # empty list
        ([1, 2, 3], 0, [1, 2, 3]),  # k = 0
        ([1, 2, 3], 3, [1, 2, 3]),  # k = length
        ([1, 2, 3], 6, [1, 2, 3]),  # k multiple of length
        ([1, 2], 2_000_000_001, [2, 1]),  # huge k
        ([1, 2, 3], 2, [2, 3, 1]),
    ]

    for method in methods:
        for values, k, expected in test_cases:
            result = to_list(method(build_list(values), k))
            assert result == expected, (method.__name__, values, k, result)

    # Random check against Python list slicing
    for _ in range(1000):
        values = [random.randint(0, 9) for _ in range(random.randint(0, 10))]
        k = random.randint(0, 30)
        expected = rotate_reference(values, k)
        for method in methods:
            assert to_list(method(build_list(values), k)) == expected, (values, k)

    print("OK")
