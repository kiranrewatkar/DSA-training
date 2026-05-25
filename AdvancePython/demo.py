'''REGULAR EXPRESSION'''
'''Compile fn()'''
# import re 
# count=0
# pattern=re.compile("function") #strinng converts into bytecode
# # print(pattern)
# matcher=pattern.finditer("A function in python is defined by a def statement. The general syntax looks like this: def function-name(parameter list): statements, i.e., the function body. The parameter pytho list consists of none or more parameters")
# # print(matcher)
# for i in matcher:
#     count+=1
#     print(i.start(),"...",i.end(),"...",i.group())
# print("The number of occurences:",count)
'''======================================================================'''
# import re
# count=0
# matcher=re.finditer("hi","hihihihi") #re.finditer("pattern","sentences")
# for i in matcher:                    #loop 4 times execute
#     count+=1
#     print(i.start(),"...",i.end(),"...",i.group())
# print("The number of occurences:",count)
'''======================================================================='''
# import re
# obj = input("Enter any Character")
# objmatch=re.finditer(obj,"a7b @k9z")
# # print(objmatch)
# for match in objmatch:
#     print(match.start(),"...",match.end(),"...",match.group())
'''========================================================================'''

'''match function()'''
# import re
# a = input("Enter string to perform match operation : ")
# mtch = re.match(a,"python is very imp lang")
# print(mtch)
# if mtch!=None:
#     print("match found at beginning level.")
#     print(mtch.start()," ",mtch.end())
# else:
#     print("There is no matching at the beginning level")
'''========================================================================='''

'''fullmatch() function'''
# import re
# a = input("Enter string to perform match operation : ")
# mtch = re.fullmatch(a,"pythonisvery")
# print(mtch)
# if mtch!=None:
#     print("match found")
#     print(mtch.start()," ",mtch.end())
# else:
#     print("Full match not found")
'''======================================================================'''

##WAP to check whether the given mail id is valid or not ?
# import re
# s=input("Enter Mail id: ")
# m=re.fullmatch("\w[a-zA-Z0-9_.]*@rbunagpur[.]in",s)
# if m!=None:
#     print("Valid mail id")
# else:
#     print("Invalid mail id")
'''============================================================================'''
# #WAP to check the valid mobile number

# import re
# mo=input("Enter Mobile no: ")
# obj =re.fullmatch("[0-9]{10}",mo)
# if obj!=None:
#     print("Valid mobile no")
# else:
#     print("Invalid mobile no")
'''============================================================================='''

# #search() function

# import re
# a = input("Enter string to perform match operation : ")
# mtch = re.search(a,"python is very imp lang")
# print(mtch)
# if mtch!=None:
#     print(mtch.start()," ",mtch.end())
# else:
#     print("match not found")
    
'''=============================================================================='''
# #findall() function

# import re
# mtch = re.findall("[^0-9]","a7b @k9z")
# print(mtch)
# if mtch!=None:
#     print(mtch)
# else:
#     print("match not found")
'''=========================================================================='''
##sub() function [substitute]

# import re
# obj = re.sub('[a-zA-Z]','*','2345 ABCD habc deff')
# print(obj)
'''==========================================================================='''
# #subn function 
# import re
# obj = re.sub('[0-7]','@','ab3gd6nkl7')
# print(obj)
# print("The string is = ",obj[0])
# print("The number of replacement is = ",obj[1])
'''============================================================================='''

#WAP to extract all mobile
#input.txt where the numbers are mixed with normal
import re
f1 = open("input.txt","r")
f2 = open("output.txt","w")
for line in f1:
    list = re.findall("[6-9][0-9]{9}",line)
    for n in list:
        f2.write(n+"\n")