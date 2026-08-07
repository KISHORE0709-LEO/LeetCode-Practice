class Solution(object):
        # This problem is House Robber I + one extra condition.
        # The only difference is: The first and last houses are adjacent.
        # Key Observation: The solution can never include both: First house and Last house
        # So there are only 2 possibilities.
        # Case 1: Rob from 0 .... n-2 (Ignore the last house.)
        # Example: 2 7 9 3 1 -> 2 7 9 3
        # Case 2: Rob from 1 .... n-1 (Ignore the first house.)
        # Example: 2 7 9 3 1 -> 7 9 3 1
        

    def helper(self, nums):
        n = len(nums)

        if n == 1:
            return nums[0]

        dp = [0] * n
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])

        for i in range(2, n):
            dp[i] = max(dp[i-1], nums[i] + dp[i-2])

        return dp[n-1]

    def rob(self, nums):
        n = len(nums)

        if n == 1:
            return nums[0]

        return max(self.helper(nums[:-1]), self.helper(nums[1:]))
        
    '''So the algorithm is
                If only one house return nums[0]

                answer1 = HouseRobber(nums[:-1])

                answer2 = HouseRobber(nums[1:])

                return max(answer1, answer2)
'''