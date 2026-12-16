'''
Leetcode #217 - Contains Duplicate
Submission Link - https://leetcode.com/problems/contains-duplicate/submissions/2218433580
'''


def main():
    nums = list(map(int, input("Enter the array values: ").split()))
    result = containsDuplicate(nums)
    print(f"The result is {result}.")


def containsDuplicate(nums: list[int]) -> bool:   #type-hints
    seen = set()
    for num in nums:
        if num in seen:
            return True
        else:
            seen.add(num)
    return False
        
main()
