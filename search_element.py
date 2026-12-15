# 5. Search an Element in BST


def search(root, key):
    if root is None:
        return False

    if root.data == key:
        return True

    if key < root.data:
        return search(root.left, key)
    else:
        return search(root.right, key)

key = 40

if search(root, key):
    print("Element Found")
else:
    print("Element Not Found")