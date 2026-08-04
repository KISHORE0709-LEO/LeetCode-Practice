class Solution(object):
    def maxSubarraySumCircular(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        total = nums[0]
        maxs = nums[0]
        mins = nums[0]
        cur_max = nums[0]
        cur_min = nums[0]

        for n in nums[1:]:
            cur_max = max(n, cur_max + n)
            maxs = max(cur_max, maxs)

            cur_min = min(n, cur_min + n)
            mins = min(cur_min, mins)

            total += n
        if maxs < 0:
            return maxs
        else:    
            return max(maxs, total - mins)

        