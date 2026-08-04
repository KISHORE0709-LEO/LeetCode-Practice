class Solution(object):
    def subarraySum(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        # prefix sum works for both positive and negative element 
        # but sliding window may fail for some negative elements

        # map = {sum : count}

        freq = {}
        prefix = 0
        count = 0

        freq[0] = 1
        for num in nums:
            prefix = prefix + num
            if (prefix - k) in freq:
                count = count + freq[prefix - k]
            if prefix in freq:
                freq[prefix] += 1
            else:
                freq[prefix] = 1
        return count