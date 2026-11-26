class Node:
    def __init__(self, value):
        self.data=value
        self.next=None

class CQueue:
    def __init__(self):
        self.front=self.rear=None
    def enqueue(self, new_node):
        if self.rear:
            self.rear.next=new_node
            self.rear=new_node
        else:
            self.front=self.rear=new_node
        self.rear.next=self.front     #added for circular
    def dequeue(self):
        if self.front:
            temp=self.front
            self.front=self.front.next
            if self.front==self.rear:
                self.front=self.rear=None
                print("Now queue is empty")
            
            
        else:
            self.front=self.front.next
            self.rear.next=self.front
        temp=None
    
    def print(self):
        temp=self.front
        while True:
            print(temp.data, "->")
            temp=temp.next
            if temp == self.front:
                break
        print()

que=CQueue()
que.enqueue(Node(15))
que.enqueue(Node(67))
que.enqueue(Node(55))
que.enqueue(Node(100))
que.enqueue(Node(88))
que.print()

que.dequeue()
que.print()

