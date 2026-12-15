# Create and Insert BST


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

root = None

values = [50, 30, 70, 20, 40, 60, 80]

for x in values:
    root = insert(root, x)

print("BST Created Successfully")