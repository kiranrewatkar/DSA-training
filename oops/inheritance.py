'''Inheritance'''

# #single level..........................................................
# class College:
#     def college_name(self):
#         print("RBU")
        
# class Student(College):
#     def student_info(self):  #member fun
#         print("Name: Kiran Rewatkar")
#         print("Branch: MCA")
 
# obj = Student()  #object create child class
# obj.college_name()
# obj.student_info()

# #multilevel....................................................................
# class College:
#     def college_name(self):
#         print("RBU")
        
# class Student(College):
#     def student_info(self):  #member fun
#         print("Name: Kiran Rewatkar")
#         print("Branch: MCA")
        
# class Exam(Student):
#     def exam_info(self):
#         print("Exam: Semester 2")

# obj = Exam()
# obj.college_name()
# obj.student_info()
# obj.exam_info()

# #multiple........................................................................

# class SubjectMarks:
#     math = int(input("Enter paper marks of maths: "))
#     DE = int(input("Enter paper marks of Design Engg: "))
#     c = int(input("Enter paper marks of C lang: "))
#     english = int(input("Enter paper marks of English: "))
    
# class PracMarks:
#     crac = int(input("Enter practical marks of c lang: "))

# class Result(SubjectMarks, PracMarks):
#     def total(self):
#         if self.math>=40 and self.DE>=40 and self.c>=40 and self.english>=40 and self.crac>=20:
#             print("congratulations! you are pass.")
#         else:
#             print("fail")
            
# obj = Result()
# obj.total()

class A:
    def add(self):
        print(2+3)
    
class B:
    def add(self):
        print(2+5)
    
class C(A,B):
    def display(self)