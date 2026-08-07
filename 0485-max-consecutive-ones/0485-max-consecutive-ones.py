class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        i = 0
        maxLen = float('-inf')
        for j in range(len(nums)):
            if (nums[j] == 0):
                i = j + 1
            maxLen = max(maxLen, j - i + 1)
        if (maxLen == float('-inf')):
            return 0
        else:
            return maxLen
        