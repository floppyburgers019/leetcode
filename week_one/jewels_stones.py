# You're given strings jewels representing the types of stones that are jewels, and stones representing the stones you have. Each character in stones is a type of stone you have. You want to know how many of the stones you have are also jewels.

# Letters are case sensitive, so "a" is considered a different type of stone from "A".

# Example 1:

# Input: jewels = "aA", stones = "aAAbbbb"
# Output: 3
# Example 2:

# Input: jewels = "z", stones = "ZZ"
# Output: 0

class Solution:
    def numJewelsInStone(self, jewels, stones):
        count=0
        for character in stones:
            if character in jewels:
                count+=1
        return count
    
jewels="aA"
stones="ZZ"
sol_instance=Solution()
print(sol_instance.numJewelsInStone(jewels, stones))

# Time and space complexity of O(n)