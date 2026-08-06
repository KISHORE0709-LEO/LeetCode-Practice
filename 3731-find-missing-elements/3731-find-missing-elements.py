class Solution(object):
    def findMissingElements(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        ma = max(nums)
        mi = min(nums)
        output = []
        for i in range (mi, ma):
            if i not in nums:
                output.append(i)
        return output