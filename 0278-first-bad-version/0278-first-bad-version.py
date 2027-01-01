# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        maxi=n
        mini=0
        while maxi>=mini:
            mid=(maxi+mini)//2
            t=isBadVersion(mid)
            if t==False:
                mini=mid+1
            else:
                maxi=mid-1
        return mini
                    

            
        
        