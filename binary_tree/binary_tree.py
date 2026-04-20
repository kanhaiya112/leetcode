from node import TreeNode, root_node


def preorder(root: TreeNode | None):
    if root:
        print(root.val, end=" ")
        preorder(root.left)
        preorder(root.right)
    return None


def inorder(root: TreeNode | None):
    if root:
        inorder(root.left)
        print(root.val, end=" ")
        inorder(root.right)
    return None


def postorder(root: TreeNode | None):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.val, end=" ")
    return None


if __name__ == "__main__":
    # preorder(root_node)
    # print()
    inorder(root_node)
    print()
    # postorder(root_node)
