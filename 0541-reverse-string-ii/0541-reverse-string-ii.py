class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        if len(s)<=k:
            return s[::-1]
        else:
            for i in range(0,len(s),2*k):
                s=s[:i]+s[i:i+k][::-1]+s[i+k:]
            return s

        