class Solution(object):
    def maximumCount(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        
        # 1. Find index of first element >= 0 (gives count of negatives)
        l, r = 0, n
        while l < r:
            m = l + (r - l) // 2
            if nums[m] >= 0:
                r = m
            else:
                l = m + 1
        neg_count = l
        
        # 2. Find index of first element > 0 (starts the positives)
        l, r = 0, n
        while l < r:
            m = l + (r - l) // 2
            if nums[m] > 0:
                r = m
            else:
                l = m + 1
        pos_count = n - l
        
        return max(neg_count, pos_count)
