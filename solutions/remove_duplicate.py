from typing import Optional

from helpers.linked_list import ListNode


class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = head
        if prev is None:
            return None
        current: ListNode | None = prev.next
        while current is not None:
            if prev.val == current.val:
                current = current.next
                prev.next = current
            else:
                prev = current
                current = current.next

        return head

    def deleteDuplicates1(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/description/
        tail: Optional[ListNode] = None
        to_equal: Optional[int] = None
        prev: Optional[ListNode] = head

        if prev is None:
            return None
        head = prev.next
        prev.next = None
        if head is None:
            return prev

        newHead: Optional[ListNode] = None
        while head is not None:
            if to_equal == prev.val:
                pass

            elif prev.val != head.val:
                if tail:
                    tail.next = prev
                    tail = prev
                else:
                    newHead = prev
                    tail = newHead

            else:
                to_equal = prev.val

            prev = head
            head = head.next
            prev.next = None

        if tail and prev.val != to_equal:
            print(prev.val != to_equal)
            tail.next = ListNode(prev.val)

        return newHead
