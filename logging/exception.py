# try:
#     a =int(input("Enter first number: "))
#     b = int(input("Enter second number: "))
#     print(a/b)
    
# except ZeroDivisionError:
#     print("Can't divide by zero! ")
# except ValueError:
#     print("Enter only integer value! ")
# except:
#     print("ABC")


    '''Can we take multiple exception in single except block?'''
    
# try:
#     a =int(input("Enter first number: "))
#     b = int(input("Enter second number: "))
#     print(a/b)
    
# except(ZeroDivisionError, ValueError) as msg:
#     print(msg)

    '''Can we use else block?'''

# try:
#     a =int(input("Enter first number: "))
#     b = int(input("Enter second number: "))
#     print(a/b)
# except ZeroDivisionError:
#     print("Can't divide by zero! ")
# except ValueError:
#     print("Enter only integer value! ")
# else:
#     print("Everything is OK")

'''Can we use finally block?'''
   
try:
    a =int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print(a/b)
except ZeroDivisionError:
    print("Can't divide by zero! ")
except ValueError:
    print("Enter only integer value! ")
finally:
    print("code executed successfully")
    
