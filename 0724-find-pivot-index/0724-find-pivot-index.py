class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        t=sum(nums)
        prefix=[0]
        sum1=0
        for i in range(1,len(nums)+1):
            sum1=sum1+nums[i-1]
            prefix.append(sum1)
            z=t-sum1
            if prefix[i-1]==z:
                return i-1
        return -1

        # prefix=[nums[0]]
        # for i in range(1,len(nums)):
        #     prefix.append(nums[i]+prefix[-1])
        # t=sum(nums)
        # return prefix
        #for i in range(len(prefix)):

            




        
        