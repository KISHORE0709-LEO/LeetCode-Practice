'''
    Solve this problem using Sliding Window
    Formula : Exactly(goal) = AtMost(goal) − AtMost(goal-1)
    
    Suppose: nums = [1,0,1,0,1], goal = 2

        Instead of counting subarrays with exactly sum 2 directly:

            Count subarrays with sum ≤ 2
            Count subarrays with sum ≤ 1
            Subtract them: Exactly (2) = AtMost(2) - AtMost(1)
'''
class Solution(object):
    def atMost(self, nums, goal):
        if goal < 0:
            return 0

        i = 0
        count = 0
        curr_sum = 0

        for j in range(len(nums)):
            curr_sum += nums[j]

            while curr_sum > goal:
                curr_sum -= nums[i]
                i += 1

            count += (j - i + 1)

        return count

    def numSubarraysWithSum(self, nums, goal):
        """
        :type nums: List[int]
        :type goal: int
        :rtype: int
        """
        return self.atMost(nums, goal) - self.atMost(nums, goal - 1)


