# class Solution(object):
#     def pivotIndex(self, nums):
#         """
#         :type nums: List[int]
#         :rtype: int
#         """
#         n = len(nums)
#         lp = [0] * n
#         rp = [0] * n

#         lp[0] = nums[0]
#         for i in range (1, n):
#             lp[i] = lp[i-1] + nums[i]

#         rp[n-1] = nums[n-1]
#         for i in range (n-2, -1, -1):
#             rp[i] = rp[i+1] + nums[i]

#         for j in range(n):
#             left = 0 if j == 0 else lp[j-1]
#             right = 0 if j == n-1 else rp[j+1]

#             if left == right:
#                 return j

#         return -1
        
class Solution(object):
    def pivotIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        total = 0
        for num in nums:
            total = total + num
        leftSum = 0
        for i in range (n):
            if (leftSum == total - leftSum - nums[i]):
                return i
            leftSum = leftSum + nums[i]
        return -1