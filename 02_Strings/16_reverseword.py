'''Reverse Each word in a string
Que: Write a python program to reverse each word in a string
Logic : Split the string into words and join them back together.
Sample input: "Hello world"
Expected output: olleH dlrow'''


str=input("Enter a string: ")

word=str.split()
reversed_word=[word[::-1]]  
print("Reversed string: "," ".join(reversed_word))