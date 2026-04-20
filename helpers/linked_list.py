from typing import Any, Iterable, Optional, Self


class ListNode:
    # Definition for singly-linked list.
    def __init__(self, val=0, next: Optional[Self] = None):
        self.val = val
        self.next = next


class LinkedList:
    def __init__(self, iterable: Optional[Iterable[Any]] = None) -> None:
        self.head: Optional[ListNode] = None
        self.tail: Optional[ListNode] = None
        self._next_node: Optional[ListNode] = None  # use in next method
        if iterable:
            [self.append(element) for element in iterable]

    def append(self, value: Any):
        new_node = ListNode(value)
        tail = self.tail
        if tail:
            tail.next = new_node
            self.tail = new_node
        else:
            self.head = new_node
            self.tail = self.head

    def __iter__(self):
        self._next_node = self.head
        return self

    def __next__(self):
        next_node = self._next_node
        if next_node:
            value = next_node.val
            self._next_node = next_node.next
            return value
        else:
            raise StopIteration
