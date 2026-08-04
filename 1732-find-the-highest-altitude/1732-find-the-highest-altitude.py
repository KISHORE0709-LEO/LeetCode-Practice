# class Solution(object):
#     def largestAltitude(self, gain):
#         """
#         :type gain: List[int]
#         :rtype: int
#         """
#         n = len(gain)
#         altitude = [0] * (n+1)
#         altitude[1] = gain[0]

#         for i in range (2, n+2):
#             altitude[i] = altitude[i-1] + gain[i-1]
#         return max(altitude)

class Solution(object):
    def largestAltitude(self, gain):
        """
        :type gain: List[int]
        :rtype: int
        """
        alt = 0
        maxAlt = 0
        for g in gain:
            alt = alt + g
            maxAlt = max(maxAlt, alt)
        return maxAlt