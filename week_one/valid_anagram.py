# Given two strings s and t, return true if t is an anagram of s, and false otherwise.

# Example 1:

# Input: s = "anagram", t = "nagaram"

# Output: true

# Example 2:

# Input: s = "rat", t = "car"

# Output: false

class Solution:
    def isAnagram(self, s,t):
        for character in s:
            if character in t:
                continue
            else:
                return False
        return True
    
s="rat"
t="car"
sol_instance=Solution()
print(sol_instance.isAnagram(s, t))

# Our solution has a space and time complexity of O(n)