class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        seen = set()
        i = 0
        maxLen = float('-inf')
        for j in range(len(s)):
            while (s[j] in seen):
                seen.remove(s[i])
                i = i + 1
            seen.add(s[j])
            maxLen = max(maxLen, j - i + 1)
        if (maxLen == float('-inf')):
            return 0
        else:
            return maxLen
        