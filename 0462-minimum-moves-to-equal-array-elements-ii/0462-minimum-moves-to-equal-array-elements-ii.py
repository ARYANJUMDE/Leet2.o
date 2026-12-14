class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        nums.sort()
        if len(nums)%2!=0:
            x=len(nums)//2
            z=nums[x]
            count=0
            for i in range(len(nums)):
                count=count+abs(nums[i]-z)
            return count
        else:
            o=(len(nums)//2)-1
            c=nums[o]
            count=0
            for i in range(len(nums)):
                count=count+abs(nums[i]-c)
            return count


        