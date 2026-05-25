'''Queue DS:- 
1. EnQueue
2. DeQueue
3. display queue
4. isEmpty()
5. isFull()
6. Delete
7. Peek()'''

# class Queue:
#     def __init__(self, size):   #self: Default argument
#         self.myQueue = []   
#         self.queueSize = size

#     def isFull(self):
#         return len(self.myQueue) == self.queueSize

#     def isEmpty(self):
#         return len(self.myQueue) == 0

#     def enQueue(self, value):
#         if self.isFull():
#             print("Queue is Full")
#         else:
#             self.myQueue.append(value)
#             print(value, "inserted")

#     def deQueue(self):
#         if self.isEmpty():
#             print("Queue is Empty")
#         else:
#             removed = self.myQueue.pop(0)
#             print(removed, "deleted")

#     def display(self):
#         print("Queue:", self.myQueue)

#     def peek(self):
#         if self.isEmpty():
#             print("Queue is Empty")
#         else:
#             print("Front element:", self.myQueue[0])

#     def delete(self):
#         self.myQueue.clear()
#         print("Queue deleted")


# size = int(input("Enter the size of Queue: "))
# obj = Queue(size)

# print("Queue has been created")

# while True:
#     print("\n1. EnQueue Operation")
#     print("2. DeQueue Operation")
#     print("3. Display Queue")
#     print("4. Delete Queue")
#     print("5. Peek")
#     print("6. Exit")

#     choice = int(input("Enter your choice: "))

#     if choice == 1:
#         value = int(input("Enter value to insert: "))
#         obj.enQueue(value)

#     elif choice == 2:
#         obj.deQueue()

#     elif choice == 3:
#         obj.display()

#     elif choice == 4:
#         obj.delete()  #complete queue delete

#     elif choice == 5:
#         obj.peek()

#     elif choice == 6:
#         print("Exiting...")
#         break

#     else:
#         print("Invalid Choice")

'''-------------------------------------------------------------------------------'''

# fruit = {}
# def addone(index):
#     if index in fruit:
#         fruit[index] += 1
#     else:
#         fruit[index] = 1
# addone('Apple')
# addone('Banana')
# addone('apple')
# print(len(fruit)')

'''-----------------------------------------------------------------------------------
Que: Write a program to accept student name and marks from the keyboard and create a dict.
also display student marks by taking student name as input.'''

n=int(input(Enter no of students: ))
d={}
for i in range(n):
    name=input("Enter name: ")
    marks=int(input("Enter marks: "))
    d[name]=marks  # add key:value
while True:
    name=input("Enter student name to get marks: ")
    marks=d.get(name,-1)
    if marks== -1:
        print("Student not found")
    else:
        print("The marks of ",name," are ",marks)
    option=input("Do you want to find another student marks [YES/NO]")
    if option == "NO":
        break
print("Thanks for using our application")