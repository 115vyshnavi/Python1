class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        nums = [-1,0,3,5,9,12]
        t = 9
        l = 0
        r = len(nums)-1
        while(l<=r):
            m = (l+r)//2
            if(m==t):
                print(m)
                break
            elif(m<t):
                l = m+1
            else:
                r = m-1