class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        x=[]
        for i in range(len(nums)):
            x.append(str(nums[i]))
        x=sorted(x,key=lambda a:a*10,reverse=True)
        if x[0]=="0":
            return "0"
        return ''.join(x)