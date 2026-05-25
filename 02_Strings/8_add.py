""""
name = "prashant"
newname = ""

for i in name:
    if i not in newname:
        newname += i

print(newname)
"""
#reverse it
""""
name = "prashant"

reverse_name = name[::-1]

print(reverse_name)
"""

#pallindrome
""""
name = "racecar"
print(name)
print(name[::-1])
if name == name[::-1]:
    print("Pallindrome")
else:
    print("Not Pallindrome")
"""

#Anagrams (same char , same length , but different word in both variables)
"""
name1 = "listen"
name2 = "silent"

count = 0

if len(name1) == len(name2):

    for i in name1:
        if i in name2:
            count += 1

    if count == len(name1):
        print("Anagram")
    else:
        print("Not Anagram")

else:
    print("Not Anagram")
"""

#count consonent and vowels
"""
vowels = ['a','e','i','o','u']
name = "hello"
cons = 0
vow = 0
for i in name:
    if i in vowels:
        vow += 1
    else:
        cons += 1
print("vowels= "vow)
print("consonent= "cons)
"""

#Count words in a string(i/p=This is a sentence expected o/p= 4)
sentence = "This is a sentence"
count = 1
for i in sentence:
    if i == " ":
        count += 1
print("Number of words =", count)