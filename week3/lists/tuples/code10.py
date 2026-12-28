class Solution(object):
    def subsets(self, nums):
        result = [[]]
        for num in nums:
            result += [curr + [num] for curr in result]
        return result
    def subsets(self, num1):
        result = [[]]
        for num in num1:
            result += [curr + [num] for curr in result]
        return result