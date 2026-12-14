class Solution(object):
    def findMissingElements(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        min_val = min(nums)
        max_val = max(nums)
        seen = set(nums)

        return [x for x in range(min_val + 1, max_val) if x not in seen]