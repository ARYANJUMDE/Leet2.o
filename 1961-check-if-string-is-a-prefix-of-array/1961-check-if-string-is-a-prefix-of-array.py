class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        # if len(s)<len(words[0]):
        #     return False
        # t=''.join(words)
        # if s==t[:len(s)]:
        #     return True
        # return False
        t=""
        for i in range(len(words)):
            t=t+words[i]
            if t==s:
                return True
        return False