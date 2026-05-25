import math
import os
import random
import re
import sys

#
# Complete the 'superDigit' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. STRING n
#  2. INTEGER k
#

def superDigit(n, k):
    # Calculate the sum of digits of n
    initial_sum = sum(int(digit) for digit in n)
    
    # Multiply by k to get the total sum of the concatenated string
    total_sum = initial_sum * k
    
    # Helper function to find the recursive digit sum
    def get_recursive_sum(value):
        if value < 10:
            return value
        
        new_sum = 0
        while value > 0:
            new_sum += value % 10
            value //= 10
        return get_recursive_sum(new_sum)

    return get_recursive_sum(total_sum)

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = first_multiple_input[0]

    k = int(first_multiple_input[1])

    result = superDigit(n, k)

    fptr.write(str(result) + '\n')

    fptr.close()
