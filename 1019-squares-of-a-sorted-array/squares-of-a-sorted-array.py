class Solution(object):
    def sortedSquares(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n = len(nums)
        l=0
        r=n-1
        new_nums = [0] * n
        pos = n-1

        while l<r:
            if (abs(nums[r]) > abs(nums[l])):
                new_nums[pos] = nums[r]*nums[r]
                r -= 1
                pos -= 1
            else:
                new_nums[pos] = nums[l]*nums[l]
                l += 1
                pos -= 1
        
        if (l == r):
            new_nums[pos] = nums[l]*nums[l]

        return new_nums
