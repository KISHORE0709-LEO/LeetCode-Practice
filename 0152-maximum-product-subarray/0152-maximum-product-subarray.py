# class Solution(object):
#     def maxProduct(self, nums):
#         """
#         :type nums: List[int]
#         :rtype: int
#         """
#         maxProduct = nums[0]
#         minProduct = nums[0]
#         total = nums[0]

#         for num in nums[1:]:
#             prevMax = maxProduct
#             prevMin = minProduct
#             maxProduct = max(num, num * prevMax, num * prevMin)
#             minProduct = min(num, num * prevMax, num * prevMin)
#             total = max(total, maxProduct)
#         return total 

class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        maxProduct = nums[0]
        minProduct = nums[0]
        total = nums[0]

        for i in range (1, len(nums)):

            if (nums[i] < 0):
                maxProduct, minProduct = minProduct, maxProduct

            maxProduct = max(maxProduct * nums[i], nums[i])
            minProduct = min(minProduct * nums[i], nums[i])
            total = max(total, maxProduct)
            
        return total