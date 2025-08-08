#Given a string s, find the length of the longest substring without repeating characters.
#Example
#Input: s = "bbbbb"
#Output: 1
#Input: s = "pwwkew"
#Output: 3
def longest_unique_substring(word):
    longest = ""
    current = ""

    for letter in word:
        if letter in current:
            index = current.index(letter)
            current = current[index + 1:]
        current += letter
        if len(current) > len(longest):
            longest = current
    return len(longest)
print(longest_unique_substring("bbbbb"))     # the Output: 1
print(longest_unique_substring("pwwkew"))    # the Output: 3
