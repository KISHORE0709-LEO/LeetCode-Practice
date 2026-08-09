class Solution(object):
    def canCross(self, stones):
        """
        :type stones: List[int]
        :rtype: bool
        """

        # dp[position] = set of jump sizes
        # that can reach this position
        dp = {}

        for stone in stones:
            dp[stone] = set()

        # Initially frog is at position 0
        # with a previous jump of 0
        dp[0].add(0)

        for stone in stones:

            for jump in dp[stone]:

                # Next possible jumps:
                # jump - 1, jump, jump + 1
                for next_jump in [jump - 1, jump, jump + 1]:

                    if next_jump <= 0:
                        continue

                    next_position = stone + next_jump

                    if next_position in dp:
                        dp[next_position].add(next_jump)

        return len(dp[stones[-1]]) > 0