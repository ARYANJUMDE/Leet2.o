class Solution:
    def canJump(self, nums: list[int]) -> bool:
        max_jump=0
        for i in range(len(nums)):
            if i>max_jump:
                return False
            curr_jump=i+nums[i]
            if curr_jump>max_jump:
                max_jump=curr_jump
            if max_jump>=len(nums)-1:
                return True
        