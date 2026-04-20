# https://leetcode.com/problems/binary-tree-preorder-traversal/description/
# Definition for a binary tree node.
from typing import List, Optional

from node import TreeNode, root_node


class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        data = []
        stack = []
        current = root
        while current or stack.__len__():
            if current:
                data.append(current.val)
                right = current.right
                if right:
                    stack.append(current.right)
                current = current.left
            else:
                current = stack.pop()
        return data


if __name__ == "__main__":
    sol = Solution()
    print(sol.preorderTraversal(root_node))
