'''create a Stack usign a linked list'''
class Node:
    def __init__(self, value = None):
        self.value = value
        self.next = None
        
class Linkedlist:
    def __init__(self):
        self.head = None
    
    def __iter__(self):
        curNode = self.head
        while curNode: 
            yield curNode
            curNode = curNode.next
        
class Stack:
    def __init__(self):
        self.Linkedlist = Linkedlist()
    
    def __str__(self):
        Values = [str(x.value) for x in self.Linkedlist]
        return '\n'.join(Values)
    
    def isempty(self):
        if self.Linkedlist.head == None:
            return True
        else:
            return False
    
    
    def push(self, Value):
        node = Node(Value)
        node.next = self.Linkedlist.head
        self.Linkedlist.head = node
        
    def pop(self):
        if self.isempty():
            return "There is no any elemetn in the stack."
        else:
            nodeValue = self.Linkedlist.head.value
            self.Linkedlist.head = self.Linkedlist.head.next
            return nodeValue
        
    def peek(self):
        if self.isempty():
            return "There is not any element in the stack"
        else:
            nodeValue = self.Linkedlist.head.value
            return nodeValue
            
customStack = Stack()
customStack.push(1)
customStack.push(2)
customStack.push(3)

print(customStack)
print("Display top Values: ")
print(customStack.peek())
print("Pop top element: ")
print(customStack.pop())
print("Now check the stack again")
print(customStack)




