class Solution(object):
    def findShortestSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        first_seen = {}
        count = {}
        degree = 0
        min_length = len(nums)

        for i, num in enumerate(nums):
            if num not in first_seen:
                first_seen[num] = i

            count[num] = count.get(num, 0) + 1
            curr_freq = count[num]

            if curr_freq > degree:
                degree = curr_freq
                min_length = i - first_seen[num] + 1
            elif curr_freq == degree:
                min_length = min(min_length, i - first_seen[num] + 1)

        return min_length
