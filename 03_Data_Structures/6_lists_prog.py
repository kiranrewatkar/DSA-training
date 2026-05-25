# myList=["Om","Ashish","Komal","Ankush",77,"Sandip",True,3.14,7]
# print(myList)
# print(type(myList))
# print(myList[0])
# print(myList[-1])
# print(myList[2:5])
# print(myList[:5])
# print(myList[0:9:2])

# myList[2]="Akshay"
# print(myList)

# if "Ankush" in myList:
#     print("YES")
# else:
#     print("NO")

# myList.append("Harsh") #Adds on top ie right side
# myList.append("Laxman")
# print(myList)

# myList.insert(3,"Sanket") #insert to add item in specific location
# print(myList)

# myList.remove(True)
# print(myList)

# newList=myList.copy() #cloning
# print(newList)

# if myList == newList:
#     print("YES.")

# myList=[["Om","Chopkar"],[82.4],[440033,"Nagpur"]]
# print(myList)
# #print(myList[row][col])
# print(myList[0][0])
# print(myList[0][1])
# print(myList[1][0])
# print(myList[2][0])
# print(myList[2][1])

# list2=[50,25.23,"Om"]
# # # del list2 #deletes the list completely
# # del list2[2]
# # print(list2)
# list2.clear()
# print(list2)

# name="OmDhanraj"
# print(name)
# myName=list(name) #typecasting
# print(myName)

# myList=[83,21,9,65,15]
# print(myList)
# myList.sort()
# print(myList)

# myList.sort(reverse=True)
# print(myList)

# myList=[83,21,9,65,15]
# newList=myList
# print(id(myList))
# print(id(newList))

# myList[0]=99
# print(newList)

# myList=[83,21,9,65,15]
# for i in myList:
#     print(i)

# ip=[0,1,4,0,2,5]
# for i in ip:
#     if i==0:
#         ip.remove(i)
#         ip.append(i)
# print(ip)
# # op=[1,4,2,5,0,0]

# a=[7,3,2,8,9]
# a.sort()
# print(a)
# print(a[-2])

# a=[1,2,3,4,5,6,7,8,9]
# a[::2]=[10,20,30,40,50,50] #Error
# print(a)

# a=[1,2,3,4,5]
# print(a[3:0:-1]) #3 starting; stop 1; dec by -1

# a=[[1,2,3,4],[4,5,6,7],[8,9,10,11],[12,13,14,15]]
# for i in range(0,4): #Only focused on outer loop; no inner loop
#     print(a[i].pop())

# fruit_list1=['Apple','Banana','Cherry','Papaya']
# fruit_list2=fruit_list1
# fruit_list3=fruit_list1[:]
# fruit_list2[0]='Guava'
# fruit_list3[1]='Kiwi'
# sum=0
# for ls in (fruit_list1,fruit_list2,fruit_list3):
#     if ls[0]=='Guava':
#         sum+=1
#     if ls[1]=='Kiwi':
#         sum+=20
# print(sum)

# A=[1,2,3]
# B=[2,3,4]
# C=[3,4,5]
# for i in A:
#     if i in B and i in C:
#         print(i)


N = int(input("Enter Size:"))
mylist=[]
for i in range(N):
    val=int(input("Enter Values: "))
    mylist.append(val)
print(mylist)
sum=0
# print(len(mylist))
for i in range (len(mylist)-1):
    if i+1 in range(len(mylist)):
        sum+=abs(mylist[i]-mylist[i+1])
print(sum)



    

