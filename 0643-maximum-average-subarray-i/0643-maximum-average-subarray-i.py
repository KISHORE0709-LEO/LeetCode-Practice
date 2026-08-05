class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        # IN QUESTION, SUBARRAY + OPERATION + LENGTH = FIXED SLIDING WINDOW

        cur_sum = 0
        for i in range(k):
            cur_sum = cur_sum + nums[i]
        maxs = cur_sum
        for i in range(k, len(nums)):
            cur_sum = cur_sum + nums[i]
            cur_sum = cur_sum - nums[i-k]
            maxs = max(maxs, cur_sum)
        return float(maxs)/k