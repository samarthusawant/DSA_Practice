# Example 3: BST with Minimum and Maximum Element
# Insert: 45, 25, 65, 15, 35, 55, 75
# - Minimum element = Leftmost node.
# - Maximum element = Rightmost node.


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

def minimum(root):
    while root.left:
        root = root.left
    return root.data

def maximum(root):
    while root.right:
        root = root.right
    return root.data

root = None

for x in [45, 25, 65, 15, 35, 55, 75]:
    root = insert(root, x)

print("Minimum:", minimum(root))
print("Maximum:", maximum(root))
