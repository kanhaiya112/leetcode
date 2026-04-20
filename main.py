from helpers.linked_list import LinkedList
from solutions.swap_pairs import Solution
from utils import tranverse

# list1 = [1, 2, 3, 3, 4, 4, 5]
list1 = [1,2,3,4]
head = LinkedList(list1).head

print(list1)
if __name__ == "__main__":
    sol = Solution()
    new_head = sol.swapPairs(head)
    tranverse(new_head)
