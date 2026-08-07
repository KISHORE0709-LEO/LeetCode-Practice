class Solution(object):
    def rob(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)

        if n == 1:
            return nums[0]
        
        dp = [0] * n  
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])

        for i in range (2, n):
            dont_rob = dp[i-1]
            rob = nums[i] + dp[i-2]

            dp[i] = max(dont_rob, rob)
        return dp[n-1]
        