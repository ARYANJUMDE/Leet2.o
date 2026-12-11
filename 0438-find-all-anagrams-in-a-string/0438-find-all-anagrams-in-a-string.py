class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        t=sorted(p)
        o=len(p)
        x=[]
        st=""
        for i in range(len(s)):
            st=st+s[i]
            if len(st)==o:
                if sorted(st)==t:
                    x.append(i+1-o)
                st=st[1:]
        return x


        