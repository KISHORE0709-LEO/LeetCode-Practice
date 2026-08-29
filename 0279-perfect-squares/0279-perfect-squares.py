class Solution(object):
    def numSquares(self, n):
        """
        :type n: int
        :rtype: int
        """
        dp = {}
        def solve(n):
            if n <= 0:
                return 0
            if n in dp:
                return dp[n]
            
            ans = n
            x = 1
            while x * x <= n:
                rem = n - x * x
                ans = min (ans, 1 + solve(rem))
                x += 1
            dp[n] = ans
            return ans
        return solve(n)
        