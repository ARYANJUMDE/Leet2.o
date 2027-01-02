class Solution:
    def secondHighest(self, s: str) -> int:
        x=set()
        s1=set()
        for i in range(0,10):
            s1.add(str(i))
        for i in range(len(s)):
            if s[i] in s1:
                x.add(int(s[i]))
        if len(x)==1 or len(x)==0:
            return -1
        else:
            t=list(x)
            t.sort()
            return t[-2]
        
            