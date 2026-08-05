class Solution(object):
    def decrypt(self, code, k):
        """
        :type code: List[int]
        :type k: int
        :rtype: List[int]
        """
        n = len(code)
        ans = [0] * n

        for i in range (n):
            sum = 0
            if (k > 0):
                for j in range (1, k+1):
                    sum = sum + code[(i+j) % n]
            elif (k < 0):
                for j in range (1, -k + 1):
                    sum = sum + code[(i-j+n) % n]
            ans[i] = sum
        return ans
        
        