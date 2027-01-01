class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()
        count=0
        left=0
        for i in range(len(s)):
            if left<len(g):
                if s[i]>=g[left]:
                    count=count+1
                    left=left+1
        return count
        