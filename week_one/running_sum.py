# Given an array nums. We define a running sum of an array as runningSum[i] = sum(nums[0]…nums[i]).

# Return the running sum of nums.


# Example 1:

# Input: nums = [1,2,3,4]
# Output: [1,3,6,10]
# Explanation: Running sum is obtained as follows: [1, 1+2, 1+2+3, 1+2+3+4].
# Example 2:

# Input: nums = [1,1,1,1,1]
# Output: [1,2,3,4,5]
# Explanation: Running sum is obtained as follows: [1, 1+1, 1+1+1, 1+1+1+1, 1+1+1+1+1].
# Example 3:

# Input: nums = [3,1,2,10,1]
# Output: [3,4,6,16,17]
 
class Solution:
    def runningSum(self, nums):
        for i in range(1, len(nums)):
            nums[i]=nums[i-1] + nums[i]
        return nums
    

nums=[3,1,2,10,1]   
sol_instance=Solution()
print(sol_instance.runningSum(nums))

# Our solution has a time complexity of O(n) and a space complexity of O(1)