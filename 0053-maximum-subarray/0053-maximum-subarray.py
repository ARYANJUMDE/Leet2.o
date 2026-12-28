class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_sum=float('-inf')
        curr_sum=0
        left=0
        right=0
        while right<len(nums):
            curr_sum=curr_sum+nums[right]
            if curr_sum<0:
                while curr_sum<0:
                    curr_sum=curr_sum-nums[left]
                    left=left+1
            if curr_sum>max_sum:
                max_sum=curr_sum
            right=right+1
        if max_sum==0 and 0 not in nums:
            return max(nums)
        return max_sum