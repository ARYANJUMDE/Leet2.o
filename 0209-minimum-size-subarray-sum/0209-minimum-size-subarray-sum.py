class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        min_len=float('inf')
        right=0
        left=0
        curr_sum=0
        count=0
        while right<len(nums):
            curr_sum=curr_sum+nums[right]
            count=count+1
            if curr_sum==target:
                if count<min_len:
                    min_len=count
            elif curr_sum>target:
                if count<min_len:
                    min_len=count
                while curr_sum>target:
                    curr_sum=curr_sum-nums[left]
                    left=left+1
                    count=count-1
                    if curr_sum>=target:
                        if count<min_len:
                            min_len=count
            right=right+1
        if min_len!=float('inf'):
            return min_len
        return 0
        
            
