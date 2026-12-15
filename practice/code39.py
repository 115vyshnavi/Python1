class Solution:
    def isUgly(self, n: int) -> bool:
        a=[]
        if n<=0:
            return False
        for i in range(2,n+1):
            if n%i==0:
                for j in range(2,int(i**0.5)+1):
                    if i%j==0:
                        break
                else:
                    a.append(i)
        print(a)
        for i in a:
            if i==2 or i==3 or i==5:
                continue
            else:
                return False
        return True