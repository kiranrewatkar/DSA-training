#Why Python is Dyanmic?
age=21
name="kiran"
pi=3.14
result=True
print(type(age)) #Returns datatype class
print(type(name))
print(id(pi)) #Address
print(id(result))

#Why fundamental datatypes are immutable?
#Same values -> Same Address (Gives reference)
maths=50
chem=50
print(id(maths))
print(id(chem))
