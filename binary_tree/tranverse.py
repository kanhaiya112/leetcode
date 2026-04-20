from node import TreeNode, root_node


def preorder(root: TreeNode | None):
    current = root
    stack = []
    while current or stack.__len__():
        if current:
            print(current.val, end=" ")
            stack.append(current.right)
            current = current.left
        else:
            current = stack.pop()


def inorder(root: TreeNode):
    stack: list[TreeNode] = []
    current = root
    while current or stack.__len__():
        if current:
            stack.append(current)
            current = current.left
        else:
            print(stack.pop().val, end=" ")
            if stack.__len__():
                next = stack.pop()
                print(next.val, end=" ")
                current = next.right


if __name__ == "__main__":
    # preorder(root_node)
    inorder(root_node)
    # postorder(root_node)
