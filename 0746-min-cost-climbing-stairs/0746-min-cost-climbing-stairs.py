class Solution(object):
    def minCostClimbingStairs(self, cost):
        """
        :type cost: List[int]
        :rtype: int
        """
        n = len(cost)
        memo = {}

        def solve(i):
            if i >= n:
                return 0

            if i in memo:
                return memo[i]

            one = cost[i] + solve(i + 1)
            two = cost[i] + solve(i + 2)

            memo[i] = min(one, two)

            return memo[i]

        return min(solve(0), solve(1))
                    