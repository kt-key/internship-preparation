'''
LeetCode #242 - Valid Anagram
Submission Link - https://leetcode.com/problems/valid-anagram/submissions/2218482136
'''

def main():
    s = input("Enter the first string: ")
    t = input("Enter the string to compare with: ")
    result = isAnagram(s,t)
    print(f"{result}")


def isAnagram(s: str, t: str) -> bool:
    if len(s) == len(t):                           #use the Counter function for faster search instead of sorting with O(NlogN)
        return sorted(s)==sorted(t)
        
    return False

main()