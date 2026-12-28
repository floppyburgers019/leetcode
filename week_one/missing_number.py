class Solution:
    def missingNumber(self, nums):
        sum=0
        for i in range(0, len(nums)):
            sum+=nums[i]
        n=len(nums)
        expected_sum=n * (n + 1) // 2
        return expected_sum-sum
    
nums=[0,1,3]
sol_instance=Solution()
print(sol_instance.missingNumber(nums))