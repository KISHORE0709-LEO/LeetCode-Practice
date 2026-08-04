# class Solution(object):
#     def runningSum(self, nums):
#         """
#         :type nums: List[int]
#         :rtype: List[int]
#         """
#         n = len(nums)
#         p = [0] * n
#         p[0] = nums[0]
#         for i in range (1, n):
#             p[i] = p[i-1] + nums[i]
#         return p

class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n = len(nums)
        for i in range (1, n):
            nums[i] = nums[i-1] + nums[i]
        return nums