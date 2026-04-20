# https://leetcode.com/problems/binary-tree-level-order-traversal/description/
# Definition for a binary tree node.
from collections import deque
from typing import List, Optional

from node import TreeNode, root_node


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        queue: deque[TreeNode] = deque()
        queue.append(root)  # type: ignore
        result = []
        while queue.__len__():
            current = queue.popleft()
            result.append(current.val)
            if current.left:
                queue.append(current.left)
            if current.right:
                queue.append(current.right)
        return result


if __name__ == "__main__":
    sol = Solution()
    d = sol.levelOrder(root=root_node)
    print(d)
