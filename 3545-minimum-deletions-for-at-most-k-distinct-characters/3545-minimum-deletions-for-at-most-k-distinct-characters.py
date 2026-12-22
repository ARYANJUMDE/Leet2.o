class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        o=""
        for i in range(len(s)):
            if s[i] not in o:
                o=o+s[i]
        if len(o)<=k:
            return 0
        else:
            t={}
            for i in s:
                if i not in t:
                    t[i]=1
                else:
                    t[i]=t[i]+1
            t=sorted(t.items(),key=lambda x:x[1])
            count=0
            z=len(t)
            for i in range(len(t)):
                count=count+t[i][1]
                if z-i-1==k:
                    return count
            
        # for i in range(len(s)):
        #     if s[i] not in t:
        #         t=t+s[i]
        # if len(t)>k:

        