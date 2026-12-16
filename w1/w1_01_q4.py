"""
W1-01 / Q4: remove duplicates while preserving first occurrence.
Example: [3,1,3,2] → [3,1,2].
"""

def main():
    nums = list(map(int, input("Enter the values: ").split()))
    unique_list = unique_in_order(nums)

    print(f"After removing duplicates: {unique_list}")


def unique_in_order(nums):
    u_li = []
    for num in nums:
        if num in u_li:
            pass
        else:
            u_li.append(num)            #'not in' should be used instead of else here
    return u_li

'''    u_li = []
    seen = set()
    for num in nums:
        if num not in seen:             #sets are better for searching, lists are more ordered
            seen.add(num)
            u_li.append(num)
    return u_li
'''    
main()



