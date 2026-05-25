# import csv
# f = open("employee.csv",'a')
# a = csv.writer(f)
# # a.writerow(["EmpID","EmpName","EmpAge"])
# empid = int(input("Enter your EmpID: "))
# empname = input("Enter your EmpName: ")
# empage = int(input("Enter your EmpAge:"))
# a.writerow([empid,empname,empage])

# print("file has created")

'''
Task:
col name = studId | studName | phy | chem | maths | total | % | result

input: studid, studname, phy, chem, maths
calculate: total , percentage
check condition all paper marks >= 40 pass else fail '''

import csv
f = open("student.csv",'a')
a = csv.writer(f)
a.writerow(["studid","studname","phy","chem","maths","total","%","result"]) #commentout after first run
studid = int(input("Enter your studid: "))
empname = input("Enter your studname: ")
phy = int(input("Enter your phy:"))
chem = int(input("Enter your chem:"))
maths = int(input("Enter your maths:"))



print("file has created")

total = phy + chem + maths
percentage = total/3

if (phy >= 40 and chem >= 40 and maths >= 40):
    result="pass"
else:
    result="fail"
    
a.writerow([studid,empname,phy,chem,maths,total,percentage,result])