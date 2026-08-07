class Solution(object):
    def longestOnes(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        # Sliding Window = If you get more than k zeros while forming the window then shrink and expand

        i = 0
        zeroCount = 0
        maxLen = 0

        for j in range (len(nums)):
            if (nums[j] == 0):
                zeroCount += 1
            while (zeroCount > k):
                if nums[i] == 0:
                    zeroCount -= 1
                i = i + 1
            maxLen = max(maxLen, j - i + 1)
        return maxLen

