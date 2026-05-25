class Node:
    def __init__(self, data):
        self.data = data    #instance variable
        self.next = None
        
class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None 

    def addnode(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = self.node
            self.tail = self.node
        else:
            self.tail.next = self.node
            self.tail      = self.node
            
    def addNodeBeginning(self, value):
        self.node = Node(value)
        if self.head is None:
            self.head = self.node
            self.tail = self.node
        else:
            self.node.next = self.head
            self.head = self.node
            
    def addNodeBetween(self, index, value):
        self.node = Node(value)
        
            
    def display(self):
        while self.head is not None:
            print(self.head.data,'|',self.head.next,'->',end='')
            self.head = self.head.next
        print()
        
        
if __name__ == "__main__":
    object = LinkedList()  # LinkedList object created
    #Menu driven options
    while True:
        print("1. Add Node LinkedList: ")
        print("2. Add Node in Beginning: ")
        print("3. Add Node in Between:")
        print("4. Add Node in End: ")
        print("5. Display the LinkedList: ")
        print("6. Exit")
        
        ch = int(input("Enter your choice: "))
        if ch == 1:
            value = int(input("Enter the value for Node: "))
            object.add_node(value)                                   #passing positional argument
            print('Node added successfully in single LinkedList.')
        elif ch == 2:
            value = int(input("Enter the value for Node: "))
            object.addNodeBeginning(value)
            print('Node added successfully in Beginning.')
            
            
            
        elif ch == 5:
            object.display()
        elif ch == 6:
            break
        else:
            print("Invalid Choice")