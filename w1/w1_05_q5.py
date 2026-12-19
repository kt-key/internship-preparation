"""
W1-01 / Q5: return the second largest distinct integer;
None if unavailable. 
Example: [4,4,2,1] → 2.
"""

def main():
    nums = list(map(int, input("Enter the values: ").split()))
    print(f"The second largest number is {second_largest(nums)}.")

def second_largest(nums):
    largest = second_largest = float("-inf")
    for num in nums:
        if num > largest:
            second_largest, largest = largest, num                      #still fragile understanding, need more understanding
        elif largest > num > second_largest:
            second_largest = num
    return None if second_largest == float("-inf") else second_largest

main()