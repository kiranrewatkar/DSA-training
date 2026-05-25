'''24. Find the First missing positive Integer:
Que: Write a function to find the first missing positive integer in an unsorted integers.
Logic: Use a loop and reposition elements to place each +ve integer at its respective index.
Sample input: [3,4,-1,1]
Sample output: 2'''

def first_missing_positive(nums):
    n = len(nums)
    
    # Reposition elements: place each number x at index x-1
    for i in range(n):
        while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
            # Swap nums[i] with the element at its target position
            correct_idx = nums[i] - 1
            nums[i], nums[correct_idx] = nums[correct_idx], nums[i]
            
    # Identify the first index where the value is not index + 1
    for i in range(n):
        if nums[i] != i + 1:
            return i + 1
            
    return n + 1

# Driver code
if __name__ == "__main__":
    sample_input = [3, 4, -1, 1]
    result = first_missing_positive(sample_input)
    print(result)
