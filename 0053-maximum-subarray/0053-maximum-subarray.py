class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        curs = nums[0]
        maxs = nums[0]

        for i in range (1, n):
            curs = max((curs + nums[i]), nums[i])
            maxs = max(curs, maxs)
        return maxs
        