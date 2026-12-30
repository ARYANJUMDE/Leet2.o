class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        t=dict()
        for i in range(len(arr)):
            if arr[i] not in t:
                t[arr[i]]=1
            else:
                t[arr[i]]=t[arr[i]]+1
        if len(t)>0:
            t=sorted(t.items(),key=lambda t:t[1])
        for i in range(len(t)):
            if t[i][1]==1:
                k=k-1
            if k==0:
                return t[i][0]
            if t[i][1]>1 and k!=0:
                return ""