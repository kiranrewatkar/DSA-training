'''Remove Leading Zeroes from a list of integers
Que: Write a function to remove leading zeroes from a list of integers.
Logic: Use list slicing or a loop to remove zeroes until a no-zero element is found.
Sample input: [0,0,1,0,0,2,3]
Sample output: [1,0,0,2,3]'''

def remove_leading_zeroes(nums):
    # Find the index of the first non-zero element
    for i in range(len(nums)):
        if nums[i] != 0:
            return nums[i:]
    # If the list consists only of zeroes, return an empty list or [0] based on requirement
    return []

# Sample usage
if __name__ == "__main__":
    sample_input = [0, 0, 1, 0, 0, 2, 3]
    result = remove_leading_zeroes(sample_input)
    print(f"Sample input: {sample_input}")
    print(f"Sample output: {result}")
    

