class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        x=s.split()
        t=""
        for i in range(0,k):
            t=t+" "+x[i]
        return t.strip()
        