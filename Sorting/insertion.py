'''
Que: Write an algorithm of insertion sort
Logic: 
Sample input : [5,3,8,6,2]
Expected output : [2,3,5,6,8]
Real life Technical example: 
Sorting Student Marks Entered One-by-One

Suppose marks are entered live into a system:

78, 45, 90, 60

Insertion Sort:

Takes 78 → sorted
Inserts 45 before 78
Inserts 90 after 78
Inserts 60 between 45 and 78

Final output:

45, 60, 78, 90'''

a = [5,3,8,6,2]

def insertion_sort(arr):
    for i in range(1,len(arr)):
        key = arr[i]
        j = i-1
        while j>=0 and arr[j]>key:
            arr[j+1] = arr[j]
            j = j- 1
        arr[j+1] = key
    return arr
print(insertion_sort(a))