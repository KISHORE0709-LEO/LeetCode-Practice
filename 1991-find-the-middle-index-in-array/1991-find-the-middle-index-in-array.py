class Solution(object):
    def findMiddleIndex(self, nums):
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