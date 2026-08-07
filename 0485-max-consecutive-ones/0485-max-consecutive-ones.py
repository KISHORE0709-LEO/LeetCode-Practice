class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        # Simpler Counting Approach
        count = 0
        maxCount = 0

        for num in nums:
            if num == 1:
                count += 1
                maxCount = max(maxCount, count)
            else:
                count = 0

        return maxCount


# SLIDING WINDOW
# class Solution(object):
#     def findMaxConsecutiveOnes(self, nums):
#         """
#         :type nums: List[int]
#         :rtype: int
#         """
#         i = 0
#         maxLen = float('-inf')

#         for j in range(len(nums)):
#             if (nums[j] == 0):
#                 i = j + 1
#             maxLen = max(maxLen, j - i + 1)

#         if (maxLen == float('-inf')):
#             return 0
#         else:
#             return maxLen
        