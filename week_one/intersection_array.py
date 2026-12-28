# Intersection is a list of distinct numbers that are in both arrays
class Solution:
    def intersectionArray(self,nums1, nums2):
        set_nums1=set(nums1)
        set_nums2=set(nums2)
        intersection_array=set_nums1.intersection(set_nums2)
        return list(intersection_array)

nums1=[1,2,2,1]
nums2=[2,2]
sol_instance=Solution()
print(sol_instance.intersectionArray(nums1, nums2))