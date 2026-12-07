# Example 2: BST with Search Operation
# Insert: 40, 20, 60, 10, 30, 50, 70

# Search for: 30


class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def insert(root, data):
    if root is None:
        return Node(data)

    if data < root.data:
        root.left = insert(root.left, data)
    else:
        root.right = insert(root.right, data)

    return root

def search(root, key):
    if root is None:
        return False

    if root.data == key:
        return True

    if key < root.data:
        return search(root.left, key)
    else:
        return search(root.right, key)

root = None

for x in [40, 20, 60, 10, 30, 50, 70]:
    root = insert(root, x)

key = 30

if search(root, key):
    print("Element Found")
else:
    print("Element Not Found")
