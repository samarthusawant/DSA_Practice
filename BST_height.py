# Calculate height of BST


def height(root):
    if root is None:
        return 0

    return 1 + max(height(root.left), height(root.right))

print("Height:", height(root))
