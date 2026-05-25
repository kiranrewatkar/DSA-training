class Node:
    def __init__(self, value=None):
        self.data = value
        self.next = None
        
    def __str__(self):
        return str(self.value)

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
    
    def __iter__(self):
        curNode = self.head
        while curNode:
            yield curNode
            curNode = curNode.next

class Queue:
    def __init__(self):
        self.linkedList = LinkedList()
    
    def __str__(self):
        values = [str(x.data) for x in self.linkedList]
        return ' '.join(values)
    
    def enqueue(self, value):
        newNode = Node(value)
        if self.linkedList.head is None:
            self.linkedList.head = newNode
            self.linkedList.tail = newNode
        else:
            self.linkedList.tail.next = newNode
            self.linkedList.tail = newNode
            
    def isEmpty(self):
        if self.linkedList.head is None:
            return True
        else:
            return False
            
    def dequeue(self):
        if self.isEmpty():
            return "The queue is empty"
        else:
            tempNode = self.linkedList.head
            if self.linkedList.head == self.linkedList.tail:
                self.linkedList.head = None
                self.linkedList.tail = None
            else:
                self.linkedList.head = self.linkedList.head.next
            return tempNode.data
    
    def peek(self):
        if self.isEmpty():
            return "The queue is empty"
        else:
            return self.linkedList.head.data

    def delete(self):
        self.linkedList.head = None
        self.linkedList.tail = None

# Example Usage
customQueue = Queue()
customQueue.enqueue(1)
customQueue.enqueue(2)
customQueue.enqueue(3)
print("Queue after enqueue:")
print(customQueue)
print("Peek element:")
print(customQueue.peek())
print("Dequeue element:")
print(customQueue.dequeue())
print("Queue after dequeue:")
print(customQueue)
customQueue.delete()
print("Queue after delete:")
print(customQueue)