# Example 5: BST with All Three Traversals
# Insert: 50, 30, 70, 20, 40, 60, 80

# Three types of traversal:
# 1. Inorder: Left → Root → Right
# 2. Preorder: Root → Left → Right
# 3. Postorder: Left → Right → Root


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

def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")

def preorder(root):
    if root:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)

def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data, end=" ")

root = None

for x in [50, 30, 70, 20, 40, 60, 80]:
    root = insert(root, x)

print("Inorder:")
inorder(root)

print("\nPreorder:")
preorder(root)

print("\nPostorder:")
postorder(root)
