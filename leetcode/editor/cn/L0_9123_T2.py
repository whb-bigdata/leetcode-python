"""COMP9123 Tutorial 2: linked lists and recursive permutations."""
from __future__ import annotations

from dataclasses import dataclass
from math import isqrt
from typing import Iterator, Optional


# Problem 1: singly linked node.
@dataclass
class Node:
    data: int
    next: Optional[Node] = None


# Problem 2: O(n) time and O(1) extra space.
def traverse(head: Optional[Node]) -> None:
    while head is not None:
        print(head.data)
        head = head.next


# Problem 3: doubly linked node.
@dataclass
class DoublyNode:
    data: int
    next: Optional[DoublyNode] = None
    prev: Optional[DoublyNode] = None


# Problem 4: return the new head, in O(1) time and space.
def insert_at_beginning(head: Optional[Node], new_data: int) -> Node:
    return Node(new_data, head)


# Problem 5: remove the first matching node, including the head if necessary.
# A missing value leaves the list unchanged. O(n) time, O(1) extra space.
def delete_singly(head: Optional[Node], key: int) -> Optional[Node]:
    if head is None:
        return None
    if head.data == key:
        return head.next
    current = head
    while current.next is not None and current.next.data != key:
        current = current.next
    if current.next is not None:
        current.next = current.next.next
    return head


# Problem 6: delete the first matching doubly linked node. O(n) time, O(1) space.
def delete_node(head: Optional[DoublyNode], key: int) -> Optional[DoublyNode]:
    current = head
    while current is not None and current.data != key:
        current = current.next
    if current is None:
        return head
    if current.prev is None:
        head = current.next
    else:
        current.prev.next = current.next
    if current.next is not None:
        current.next.prev = current.prev
    current.next = current.prev = None
    return head


# Problem 7(a): yield values backwards without modifying the list.
# Repeatedly scan to the predecessor: O(n^2) time and O(1) extra space.
def reverse_constant_space(head: Optional[Node]) -> Iterator[int]:
    end = None
    while head is not end:
        current = head
        while current.next is not end:
            current = current.next
        yield current.data
        end = current


# Problem 7(b): retain block-start cursors, then scan each block backwards.
# O(sqrt(n)) cursors; O(n sqrt(n)) time, without changing the list.
def reverse_sqrt_space(head: Optional[Node]) -> Iterator[int]:
    length = 0
    current = head
    while current is not None:
        length += 1
        current = current.next
    if length == 0:
        return
    block_size = max(1, isqrt(length))
    starts = []
    current = head
    for index in range(length):
        if index % block_size == 0:
            starts.append(current)
        current = current.next
    for block in range(len(starts) - 1, -1, -1):
        count = min(block_size, length - block * block_size)
        for offset in range(count - 1, -1, -1):
            current = starts[block]
            for _ in range(offset):
                current = current.next
            yield current.data


# Problem 8: backtracking yields n! permutations; O(n) working space, excluding output.
def permutations(n: int) -> Iterator[tuple[int, ...]]:
    if n < 0:
        raise ValueError('n must be non-negative')
    used = [False] * (n + 1)
    path = []

    def visit() -> Iterator[tuple[int, ...]]:
        if len(path) == n:
            yield tuple(path)
            return
        for value in range(1, n + 1):
            if not used[value]:
                used[value] = True
                path.append(value)
                yield from visit()
                path.pop()
                used[value] = False

    yield from visit()


# Problem 9: tail makes append O(1); delete, find_middle and reverse are O(n).
# Reverse is in-place; all operations use O(1) auxiliary space.
class SinglyLinkedList:
    def __init__(self) -> None:
        self.head: Optional[Node] = None
        self.tail: Optional[Node] = None

    def append(self, value: int) -> None:
        node = Node(value)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node

    def delete(self, value: int) -> bool:
        previous, current = None, self.head
        while current is not None and current.data != value:
            previous, current = current, current.next
        if current is None:
            return False
        if previous is None:
            self.head = current.next
        else:
            previous.next = current.next
        if current is self.tail:
            self.tail = previous
        return True

    def find_middle(self) -> Optional[int]:
        """Return the second middle for even lengths, or None when empty."""
        slow = fast = self.head
        while fast is not None and fast.next is not None:
            slow, fast = slow.next, fast.next.next
        return None if slow is None else slow.data

    def reverse(self) -> None:
        previous, current = None, self.head
        self.tail = self.head
        while current is not None:
            following = current.next
            current.next = previous
            previous, current = current, following
        self.head = previous


if __name__ == '__main__':
    linked = SinglyLinkedList()
    for value in (1, 2, 3, 4):
        linked.append(value)
    assert linked.find_middle() == 3
    assert list(reverse_constant_space(linked.head)) == [4, 3, 2, 1]
    assert list(reverse_sqrt_space(linked.head)) == [4, 3, 2, 1]
    assert linked.delete(2) and not linked.delete(9)
    linked.reverse()
    assert list(reverse_constant_space(linked.head)) == [1, 3, 4]
    assert len(list(permutations(3))) == 6
    print('Tutorial 2 checks passed.')
