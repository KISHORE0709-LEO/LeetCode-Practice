class Solution(object):
    def minSubArrayLen(self, target, nums):
        """
        :type target: int
        :type nums: List[int]
        :rtype: int
        """
        sum = 0
        i = 0
        minLen = float('inf')
        for j in range (len(nums)):
            sum = sum + nums[j]
            while (sum >= target):
                length = j - i + 1
                minLen = min(minLen, length)
                sum = sum - nums[i]
                i = i + 1
        if (minLen == float('inf')):
            return 0
        else:
            return minLen
        