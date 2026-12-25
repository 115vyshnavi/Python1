class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        seen = set()
        
        while n != 1 and n not in seen:
            seen.add(n)
            n = self.get_next(n)
            
        return n == 1

    def get_next(self, num):
        total = 0
        while num > 0:
            digit = num % 10
            total += digit * digit
            num //= 10
        return total
