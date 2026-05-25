''' Selection sort:-
Expected input: 20,12,10,15,2
Expected output: 2,10,12,15,20'''

arr = [20,12,10,15,2]
for i in range(len(arr)):
    min = i
    
    j =i+1
    while j < len(arr):
        if arr[j] < arr[min]:
            min = j
        j = j+1
        arr[min],arr[i] = arr[i],arr[min]
        
print(arr)