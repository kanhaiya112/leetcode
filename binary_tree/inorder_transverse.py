# https://leetcode.com/problems/binary-tree-inorder-traversal/
# Definition for a binary tree node.
from typing import List, Optional

from node import TreeNode, root_node


class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        current = root
        data = []
        stock: list[TreeNode] = []
        while current or stock.__len__():
            if current:
                stock.append(current)
                current = current.left
            else:
                next = stock.pop()
                data.append(next.val)
                current = next.right

        return data


if __name__ == "__main__":
    sol = Solution()
    print(sol.inorderTraversal(root_node))
