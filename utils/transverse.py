from typing import Optional

from helpers.linked_list import ListNode


def tranverse(head_node: Optional[ListNode], expected: Optional[list] = None):
    c = head_node
    if expected:
        index = 0
        while c:
            print(c.val, expected[index])
            index += 1
            c = c.next
        if expected.__len__() != index + 1:
            print("There are some more elements => ", expected[index:])
    else:
        while c:
            print(c.val)
            c = c.next
