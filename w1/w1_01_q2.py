"""
W1-01 / Q2: return the largest integer without max() or sorting;
return None for empty input.
Example: [-5,-2,-9] → -2.
"""

def largest(nums):              #had to take help with the counter and loop issues
    if len(nums) == 0:
        return None
    else:
        largest_num = nums[0]
        for i in range(0,len(nums)):
            if nums[i] > largest_num:
                largest_num = nums[i]
                
    return largest_num

nums = list(map(int, input("Enter the values: ").split()))
print(largest(nums))