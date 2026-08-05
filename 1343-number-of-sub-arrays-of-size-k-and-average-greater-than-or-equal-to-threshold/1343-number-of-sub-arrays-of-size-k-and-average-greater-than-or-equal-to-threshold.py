class Solution(object):
    def numOfSubarrays(self, arr, k, threshold):
        """
        :type arr: List[int]
        :type k: int
        :type threshold: int
        :rtype: int
        """
        cur_sum = 0
        count = 0

        for i in range(k):
            cur_sum = cur_sum + arr[i]
        if (cur_sum//k) >= threshold:
            count += 1
        
        for i in range(k, len(arr)):
            cur_sum = cur_sum + arr[i]
            cur_sum = cur_sum - arr[i-k]
            if (cur_sum//k) >= threshold:
                count += 1
        return count
        