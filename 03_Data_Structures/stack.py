#Stack Implementation using List/Array -> No Size Limit
class Stack:
    def __init__(self):
        self.myStack=[] #Empty Stack 

    def push(self, value):
        self.myStack.append(value)
        print("Element Pushed.")
    
    def display(self):
        print(self.myStack)
    
    def isEmpty(self):
        if self.myStack==[]:
            return True
        else:
            return False
    
    def pop(self):
        if self.isEmpty():
            print("Stack is Empty")
        else:
            print(self.myStack.pop())
    
    def peek(self):
        if self.isEmpty():
            print("Stack Empty")
        else:
            print(self.myStack[-1])
    
    def deleteStack(self):
        self.myStack=None

obj=Stack()
print("Stack Created.")
while True:
    print()
    print("--STACK MENU OPERATIONS--")
    print("1. Push Operation")
    print("2. Display")
    print("3. Pop Operation")
    print("4. Peek Operation")
    print("5. Delete Stack")
    print("7. Exit")
    ch=int(input("Enter Your Choice:"))
    if ch==1:
        value=int(input("Enter value to push: "))
        obj.push(value)
    elif ch==2:
        obj.display()
    elif ch==3:
        obj.pop()
    elif ch==4:
        obj.peek()
    elif ch==5:
        obj.deleteStack()
    else:
        exit()

#----------------------------------------------------------------
#Stack Implementation using List/Array -> Size Limit
class Stack:
    def __init__(self, size):
        self.myStack=[] #Empty Stack 
        self.stackSize=size #size defined 

    def push(self, value):
        if self.isFull():
            print("Stack is Full.")
        else:
            self.myStack.append(value)
            print("Element Pushed.")
       
    def display(self):
        print(self.myStack)
    
    def isEmpty(self):
        if self.myStack==[]:
            return True
        else:
            return False
    
    def isFull(self):
        if len(self.myStack)==self.stackSize:
            return True
        else:
            return False
    
    def pop(self):
        if self.isEmpty():
            print("Stack is Empty")
        else:
            print(self.myStack.pop())
    
    def peek(self):
        if self.isEmpty():
            print("Stack Empty")
        else:
            print(self.myStack[-1])
    
    def deleteStack(self):
        self.myStack=None

size=int(input("Enter Size of Stack: "))
obj=Stack(size)
print("Stack Created.")
while True:
    print()
    print("--STACK MENU OPERATIONS--")
    print("1. Push Operation")
    print("2. Display")
    print("3. Pop Operation")
    print("4. Peek Operation")
    print("5. Delete Stack")
    print("7. Exit")
    ch=int(input("Enter Your Choice:"))
    if ch==1:
        value=int(input("Enter value to push: "))
        obj.push(value)
    elif ch==2:
        obj.display()
    elif ch==3:
        obj.pop()
    elif ch==4:
        obj.peek()
    elif ch==5:
        obj.deleteStack()
    else:
        exit()