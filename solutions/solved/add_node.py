# Definition for singly-linked list.
from typing import Optional

from helpers.linked_list import ListNode


class Solution:
    @staticmethod
    def _add(total: int, carry: int) -> tuple[int, int]:
        # return Tuple[sum, carry]
        sum = total + carry
        if sum > 9:
            return (sum % 10, 1)
        return (sum, 0)

    def addTwoNumbers(
        self, l1: Optional[ListNode], l2: Optional[ListNode]
    ) -> Optional[ListNode]:
        carry = 0
        if l1 is not None and l2 is not None:
            sum, carry = self._add(l1.val + l2.val, carry)
            result = ListNode(sum)
            l1 = l1.next
            l2 = l2.next
        elif l1 is not None:
            sum, carry = self._add(l1.val, carry)
            result = ListNode(sum)
            l1 = l1.next
        elif l2 is not None:
            sum, carry = self._add( l2.val, carry)
            result = ListNode(sum)
            l2 = l2.next
        else:
            return None
        tail = result
        while l1 is not None and l2 is not None:
            sum, carry = self._add(l1.val + l2.val, carry)
            temp = l1
            l1 = l1.next
            temp.val = sum

            tail.next = temp
            tail = temp

            l2 = l2.next

        if l2 is not None:
            l1 = l2

        while l1 is not None:
            sum, carry = self._add(l1.val , carry)
            temp = l1
            l1 = l1.next

            temp.val = sum
            
            tail.next = temp
            tail = temp

        if carry:
            newNode = ListNode(carry)
            tail.next = newNode

        return result
