"""
W1-01 / Q6: check for Palindrome;
ignore case and non-alphanumeric characters.
Example: "A man, a plan, a canal: Panama" → True.
"""

def main():
    text = input("Enter the text to check: ")

    print(f"The result is {is_palindrome(text)}.")


def is_palindrome(text):
    txt = "".join(x for x in text.lower() if x.isalpha())           #list comprehension or create an empty list 
    return txt == txt[::-1]

main()