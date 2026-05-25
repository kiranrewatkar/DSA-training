'''Types of Variables'''
'''============================================================================
   ============================================================================'''
'''Instance Variables'''
# class New:
#     def __init__(self):
#         self.a = 10
        
# obj1 = New()
# obj2 = New()
# obj3 = New()
# obj1.a = 20

# print(obj1.a)
# print(obj2.a)
# print(obj3.a)

'''-Instance variable is always dependent on state of object.'''

'''------------------------------------------------------------------------'''

'''Static Variables'''
# class New:
#     a = 10
#     def __init__(self):
#         self.name="kiran"

# obj1 = New()
# obj2 = New()
# obj3 = New()
# New.a = 50

# print(obj1.a)
# print(obj2.a)
# print(obj3.a)

'''using a class name to do any kind of operation with static variable'''

'''--------------------------------------------------------------------------------'''

# class College:
#     collegename = "Modern College"  #static var (1 memory)
#     def __init__ (self):
#         self.studentname = "kiran" #instance variable (3 separate memory)
    
# principal = College()   #object creation
# teacher = College()
# accountant = College()
# print("principal = ",principal.collegename,"...",principal.studentname)
# print("teacher = ",teacher.collegename,"...",teacher.studentname)
# print("accountant = ",accountant.collegename,"...",accountant.studentname)
# College.collegename="HBD"   #second way to add static variable
# principal.studentname="kiran rewatkar"
# print("teacher = ",teacher.collegename,"|",teacher.studentname)
# print("principal = ",principal.collegename,"|",principal.studentname)
# print("accountant = ",accountant.collegename,"|",accountant.studentname)

'''------------------------------------------------------------------------------------'''
# class Node:
#     def __init__(self,data):
#         self.data = data
#         self.next = None

# class LinkedList:
#     def __init__(self):
#         self.head = None
        
# linkedlist = LinkedList()
# linkedlist.head = Node(5)
# second          = Node(10)
# third           = Node(15)
# fourth          = Node(20)


# #connecting nodes
# linkedlist.head.next = second
# second.next = third
# third.next = fourth
# fourth.next = None

# #display linkedlist
# while linkedlist.head != None:
#     print(linkedlist.head.data,"|",linkedlist.head.next, "-> ", end="")
#     linkedlist.head = linkedlist.head.next

'''-------------------------------------------------------------------------------------------'''
