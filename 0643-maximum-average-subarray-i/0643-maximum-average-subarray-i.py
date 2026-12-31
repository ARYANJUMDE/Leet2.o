class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        left=0
        right=0
        sum1=0
        max_avg=float('-inf')
        while right<len(nums):
            if right-left<k:
                sum1=sum1+nums[right]
            if right-left==k-1:
                avg=sum1/k
                if avg>max_avg:
                    max_avg=avg
                sum1=sum1-nums[left]
                left=left+1
            right=right+1
        return max_avg
                




        