# Given a string s, find the first non-repeating character in it and return its index. If it does not exist, return -1.

# Example 1:

# Input: s = "leetcode"

# Output: 0

# Explanation:

# The character 'l' at index 0 is the first character that does not occur at any other index.

# Example 2:

# Input: s = "loveleetcode"

# Output: 2

# Example 3:

# Input: s = "aabb"

# Output: -1
from collections import Counter
class Solution:
    def firstUniqueChar(self, s):
        s=s.lower()
        char_count=Counter(s)
        for i , char in enumerate(char_count):
            if char_count[char] == 1:
                return i
        return -1
        
s="lleettccooddee"
sol_instance=Solution()
print(sol_instance.firstUniqueChar(s))