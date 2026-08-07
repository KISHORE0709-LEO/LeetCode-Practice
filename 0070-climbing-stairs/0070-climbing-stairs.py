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