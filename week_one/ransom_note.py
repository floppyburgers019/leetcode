#  Given two strings ransomNote and magazine, return true if ransomNote can be constructed by using the letters from magazine and false otherwise.

# Each letter in magazine can only be used once in ransomNote.

# Example 1:

# Input: ransomNote = "a", magazine = "b"
# Output: false
# Example 2:

# Input: ransomNote = "aa", magazine = "ab"
# Output: false
# Example 3:

# Input: ransomNote = "aa", magazine = "aab"
# Output: true

class Solution:
    def canConstruct(self, ransomNote, magazine):
        magazine_count={}
        for character in magazine:
            if character in magazine_count:
                magazine_count[character]+=1
            else:
                magazine_count[character]=1
        for character in ransomNote:
            if magazine_count.get(character,0) == 0:
                return False
            magazine_count[character]-=1
        
        return True
                
        
ransomNote="aa" 
magazine="aab"  
sol_instance=Solution()
print(sol_instance.canConstruct(ransomNote, magazine))