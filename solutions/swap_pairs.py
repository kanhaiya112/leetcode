from typing import Optional

from helpers.linked_list import ListNode


class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # https://leetcode.com/problems/swap-nodes-in-pairs/
        prev = head
        if prev is None:
            return prev
        current = prev.next

        while current:
            temp = current.next
            if temp is not None:
                prev.next = current.next
                current.next = prev
                prev = temp
                current = prev.next
            else:
                break
        return head
