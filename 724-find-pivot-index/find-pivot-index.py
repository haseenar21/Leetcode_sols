class Solution(object):
    def pivotIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        
        def rangeSum(l,r,num):
            if l > r:
                return 0
            if l == 0:
                return num[r]
            return(num[r] - num[l-1])
        
        n = len(nums)
        # prefix = [0]*n
        # prefix[0] = nums[0]

        # for i in range(n):
        #     prefix[i] = prefix[i-1] + nums[i]

        for i in range(1,n):
            nums[i] = nums[i-1] + nums[i]

        for i in range(n):
            left = rangeSum(0,i-1,nums)
            right = rangeSum(i+1,n-1,nums)
    
            if left == right:
                return i
        return -1

                



        