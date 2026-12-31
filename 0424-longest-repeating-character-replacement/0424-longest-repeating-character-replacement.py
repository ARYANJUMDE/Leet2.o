class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        t=set()
        for ch in s:
            if ch not in t:
                t.add(ch)
        z=list(t)
        max_len=float('-inf')
        for i in range(len(z)):
            right=0
            left=0
            count=0
            p=k
            while right<len(s):
                if s[right]==z[i]:
                    count=count+1
                if s[right]!=z[i] and p>0:
                    count=count+1
                    p=p-1
                elif s[right]!=z[i] and p==0:
                    while p==0:
                        if s[left]!=z[i]:
                            p=p+1
                        count=count-1
                        left=left+1
                    count=count+1
                    p=p-1
                if count>max_len:
                    max_len=count
                right=right+1
        return max_len
                    


        
        