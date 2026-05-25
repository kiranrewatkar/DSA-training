def rotateLeft(d, arr):
    # The number of rotations can be simplified using modulo
    # though d is usually < len(arr) in this problem
    n = len(arr)
    d = d % n
    
    # Slice the array from index d to the end, 
    # and append the slice from the beginning to index d
    return arr[d:] + arr[:d]

if __name__ == '__main__':
    # Example usage for HackerRank format
    first_multiple_input = input().rstrip().split()
    n = int(first_multiple_input[0])
    d = int(first_multiple_input[1])
    arr = list(map(int, input().rstrip().split()))

    result = rotateLeft(d, arr)
    print(*(result))
