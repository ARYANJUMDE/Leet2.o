class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        t=sum(nums)
        prefix=[0]
        sum1=0
        for i in range(len(nums)):
            sum1=sum1+nums[i]
            z=t-sum1
            if prefix[-1]==z:
                return i
            prefix.append(sum1)
        return -1

        # prefix=[nums[0]]
        # for i in range(1,len(nums)):
        #     prefix.append(nums[i]+prefix[-1])
        # t=sum(nums)
        # return prefix
        #for i in range(len(prefix)):

            




        
        