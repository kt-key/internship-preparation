'''
Leetcode #1 - Two Sum
Submission Link - https://leetcode.com/problems/two-sum/submissions/2219776557
'''

def main():
    nums = list(map(int, input("Enter the array values: ").split()))
    target = int(input("Enter the target value: "))

    print(f"The required indices are: {twosum(nums, target)}")

def twosum(nums, target):
    for i in range(len(nums)):
        for j in range(i+1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i,j]


main()