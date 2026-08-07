'''
    Recursion

    class Solution(object):
        def climb(self, n):
            if n == 0 or n == 1:
                return 1
            return self.climb(n - 1) + self.climb(n - 2)

        def climbStairs(self, n):
            """
            :type n: int
            :rtype: int
            """
            return self.climb(n)
'''

'''
    Memoization

    class Solution:
    def climbStairs(self, n):
        memo = {}
        return self.helper(n, memo)
    def helper(self, n, memo):
        if n == 0 or n == 1:
            return 1
        if n not in memo:
            memo[n] = self.helper(n-1, memo) + self.helper(n-2, memo)
        return memo[n]
'''

'''
    Tabulation

    class Solution:
    def climbStairs(self, n):
        if n == 0 or n == 1:
            return 1
        dp = [0] * (n + 1)
        dp[0] = 1
        dp[1] = 1
        
        for i in range (2, n+1):
            dp[i] = dp[i-1] + dp[i-2]
        return dp[n]
'''

# Space Optimization

class Solution:
    def climbStairs(self, n):
        if n == 0 or n == 1:
            return 1
        prev, curr = 1, 1
        for i in range(2, n+1):
            temp = curr
            curr = prev + curr
            prev = temp
        return curr
