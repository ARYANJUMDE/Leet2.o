class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        if k<=1:
            return 0
        curr_prod=1
        count=0
        right=0
        left=0
        while right<len(nums):
            curr_prod=curr_prod*nums[right]
            while curr_prod>=k:
                curr_prod=curr_prod//nums[left]
                left=left+1
            count=count+(right-left)+1
            right=right+1
        return count
        