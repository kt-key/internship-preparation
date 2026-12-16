"""
W1-01 / Q3: return a dictionary of frequencies.
Example: ["a","b","a"] → {"a":2,"b":1}
"""

def main():
    words = list(input("Enter the terms: ").split())
    frequency_dict = word_counts(words)
    
    print(f"The dictionary with frequencies is {frequency_dict}")


def word_counts(words):                 #can use Collection module, with Counter function                             
    word_dict = {}
            
    for keys in words:                  #while-try not required
        if keys in word_dict:
            word_dict[keys]+=1
        else:
            word_dict[keys]=1           #no need of update(), directly add keys using [] to dict or +=1

    return word_dict


main()