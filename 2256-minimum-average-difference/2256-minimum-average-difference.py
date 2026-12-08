class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        if len(nums)==1:
            return 0
        sum1=sum(nums)
        sum2=0
        count1=0
        count2=len(nums)
        min_diff=float('inf')
        min_index=float('-inf')
        for i in range(len(nums)):
            sum1=sum1-nums[i]
            sum2=sum2+nums[i]
            count1=count1+1
            count2=count2-1
            div1=sum2//count1
            if count2>0:
                div2=sum1//count2
            else:
                div2=0
            if abs(div1-div2)<min_diff:
                min_diff=abs(div1-div2)
                min_index=i
        return min_index


        