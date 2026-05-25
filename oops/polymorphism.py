# class Rbi:
    
#     def home_loan(self):
#         print("Home loan = 8%")
    
#     def education_loan(self):
#         print("Education loan = 9%")
    
# class Sbi(Rbi):
#     def education_loan(self):
#         print("Education Loan = 10%")
#         super().education_loan()
        
# obj = Sbi()
# obj.education_loan()

class Rbi:
    
    def __init__(self):
        print("Parent class constructor")
    
class Sbi(Rbi):
    def __init__(self):
        print("Child class constructor")
        super().__init__()
        
obj = Sbi()
