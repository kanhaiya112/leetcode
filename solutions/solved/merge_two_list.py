from typing import Optional

from helpers.linked_list import ListNode


class Solution:
    def mergeTwoLists(
        self, list1: Optional[ListNode], list2: Optional[ListNode]
    ) -> Optional[ListNode]:
        if list1 is None and list2 is None:
            return list1

        elif not all([list1, list2]):
            return list1 if list1 is not None else list2

        if list1.val > list2.val:
            list1, list2 = list2, list1

        prev = list1
        current_1: ListNode = prev.next
        current_2: ListNode = list2

        while current_1 and current_2:
            if current_1.val < current_2.val:
                prev = current_1
                current_1 = current_1.next
            else:
                temp: ListNode = current_2
                prev.next = temp
                current_2 = temp.next
                temp.next = current_1
                prev = temp

        if current_2:
            current = prev.next
            while current:
                current = current.next
                prev = current
            prev.next = current_2

        return list1
