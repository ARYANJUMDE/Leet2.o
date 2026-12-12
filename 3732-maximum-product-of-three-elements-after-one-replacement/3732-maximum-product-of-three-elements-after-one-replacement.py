class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        x=[]
        for i in range(len(nums)):
            if nums[i]<0:
                x.append([abs(nums[i]),-1])
            else:
                x.append([nums[i],1])
        x=sorted(x,key=lambda x:x[0],reverse=True)
        if (x[0][1]==-1 and x[1][1]==-1) or (x[0][1]==1 and x[1][1]==1):
            return x[0][0]*x[1][0]*10**5
        if (x[0][1]==-1 and x[1][1]==1) or (x[0][1]==1 and x[1][1]==-1):
            return abs(x[0][0]*x[1][0]*(-10**5))
        

        