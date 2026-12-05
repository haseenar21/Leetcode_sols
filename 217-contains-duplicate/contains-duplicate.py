class Solution(object):
    def containsDuplicate(self, nums):
        freq = {}

        for x in nums:
            freq[x] = freq.get(x,0)+1

        for num, value in freq.items():
            if value > 1:
                return True
        return False

        



        