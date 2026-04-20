from typing import Any


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left: Any = left
        self.right: Any = right


root_node = TreeNode(1)
node2 = TreeNode(2)
node3 = TreeNode(3)
node4 = TreeNode(4)
node5 = TreeNode(5)

root_node.left = node2
root_node.right = node3
node2.left = node4
node2.right = node5
node3.left = TreeNode(6)
node3.right = TreeNode(7)
node5.left = TreeNode(10)
node5.right = TreeNode(11)
