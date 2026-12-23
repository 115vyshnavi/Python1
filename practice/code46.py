from collections import Counter

class Solution(object):
    def findEvenNumbers(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        available = Counter(digits)
        result = []
        
        for num in range(100, 1000, 2):
            hundreds = num // 100
            tens = (num // 10) % 10
            ones = num % 10
            
            needed = Counter([hundreds, tens, ones])
            
            if all(available[d] >= needed[d] for d in needed):
                result.append(num)
                
        return result
