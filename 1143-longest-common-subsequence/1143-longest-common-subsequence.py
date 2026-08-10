class Solution(object):
    def longestCommonSubsequence(self, text1, text2):
        """
        :type text1: str
        :type text2: str
        :rtype: int
        """

        """A subsequence: Does not require characters to be contiguous and Must preserve the relative order """
        m = len(text1)
        n = len(text2)
        
        dp = []

        for _ in range(m + 1):
            row = [0] * (n + 1)
            dp.append(row)
        
        for i in range(1, m + 1):

            # Go through text2
            for j in range(1, n + 1):

                # If current characters are same
                if text1[i - 1] == text2[j - 1]:

                    # Take diagonal + 1
                    dp[i][j] = dp[i - 1][j - 1] + 1

                else:

                    # Characters are different
                    # Take best of top and left
                    dp[i][j] = max(
                        dp[i - 1][j],
                        dp[i][j - 1]
                    )

        # Bottom-right cell contains answer
        return dp[m][n]