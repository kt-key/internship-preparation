"""
W1-01 / Q7: return the integer or None for invalid input;
handle ValueError.
Example: "12" → 12; "abc" → None.
"""

def main():
    text = input("Enter the text: ")
    result = safe_int(text)
    print(result)


def safe_int(text):
    try:
        return int(text)
    except ValueError:
        return None

main()