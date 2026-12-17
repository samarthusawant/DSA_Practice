# Postorder traversal (Left → Right → Root)


def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data, end=" ")

postorder(root)
