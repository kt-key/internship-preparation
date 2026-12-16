"""
W1-01 / Q1: Count even integers.
Example: [1, 2, 4, 7] -> 2
"""

def count_evens(num):
    count = 0
    for i in nums:
        if i%2==0:
            count+=1
    
    return count

nums = list(map(int, input("Enter the values: ").split()))      #took help regarding this line, how to input->list

print("Count of even integers:",count_evens(nums))