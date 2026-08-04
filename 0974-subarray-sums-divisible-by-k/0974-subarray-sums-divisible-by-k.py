class Solution(object):
    def subarraysDivByK(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        freq = {}
        prefix = 0
        count = 0

        freq[0] = 1
        for num in nums:
            prefix = prefix + num
            rem = prefix % k
            if rem in freq:
                count = count + freq[rem]
                freq[rem] += 1
            else:
                freq[rem] = 1
        return count