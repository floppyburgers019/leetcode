from collections import Counter
class Solution:
    def singleNumber(self, nums):
        nums_count=Counter(nums)
        for key, value in nums_count.items():
            if value == 1:
                return key
nums=[1,1,2,3,3,4,4,5,5]
sol_instance=Solution()
print(sol_instance.singleNumber(nums))
