
# Doubly Linked List

class node:
    def __init__(self, value):
        self.data = value
        self.next = None
        self.prev = None


class dll:
    def __init__(self):
        self.head = None

    def append(self, new_node):
        if self.head == None:
            self.head = new_node
        else:
            temp = self.head

            while temp.next:
                temp = temp.next

            temp.next = new_node
            new_node.prev = temp

    def print(self):
        temp = self.head

        while temp:
            print(temp.data)
            temp = temp.next

    def print_reverse(self):
        temp = self.head

        if temp == None:
            return

        while temp.next:
            temp = temp.next

        while temp:
            print(temp.data)
            temp = temp.prev


list1 = dll()

n1 = node(10)
n2 = node(20)

list1.append(n1)
list1.append(n2)
list1.append(node(30))
list1.append(node(40))

print("Forward Traversal:")
list1.print()

print("Reverse Traversal:")
list1.print_reverse()
