class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        window = sum(nums[:k])
        max_avg = window/float(k)

        for i in range(k,len(nums)):
            window += nums[i] - nums[i-k]
            max_avg = max(max_avg, window/float(k))

        return max_avg
