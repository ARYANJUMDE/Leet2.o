class Solution:
    def replaceDigits(self, s: str) -> str:
        st=""
        for i in range(len(s)):
            if i%2==0:
                st=st+s[i]
            else:
                p=ord(st[-1])
                z=p+int(s[i])
                st=st+chr(z)
        return st


        