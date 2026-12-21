class Solution:
    def findKthPositive(self, arr: list[int], k: int) -> int:
        for i in range(1,99999):
            if i not in arr:
                k=k-1
            if k==0:
                return i
            

