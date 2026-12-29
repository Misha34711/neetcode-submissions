from math import ceil
class Solution:
    def check(self,rate: int, piles: List[int], hours:int) -> bool:
        re=0
        for i in piles:
            re+=int(ceil(i/rate))
        if re<=hours:
            return True
        else:
            return False

    def minEatingSpeed(self, piles: List[int], hours: int) -> int:
        l=1
        h=max(piles)
        while(l<h):
            mid=(l+h)//2
            if self.check(mid,piles,hours)==True:
                h=mid
            else:
                l=mid+1
        return l
            
        

        