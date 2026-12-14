# Preorder traversal (Root → Left → Right)


def preorder(root):
    if root:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)

preorder(root)
