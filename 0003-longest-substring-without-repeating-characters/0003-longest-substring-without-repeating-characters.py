class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if s=="":
            return 0
        t=set()
        right=0
        left=0
        max_len=float('-inf')
        while right<len(s):
            if s[right] not in t:
                t.add(s[right])
                if len(t)>max_len:
                    max_len=len(t)
            else:
                while s[right] in t:
                    t.remove(s[left])
                    left=left+1
                t.add(s[right])
            right=right+1
        return max_len