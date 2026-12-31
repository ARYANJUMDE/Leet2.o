class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left=0
        right=0
        max_len=float('-inf')
        count=0
        while right<len(nums):
            if nums[right]==1:
                count=count+1
            if nums[right]==0 and k>0:
                count=count+1
                k=k-1
            elif nums[right]==0 and k==0:
                while k==0:
                    if nums[left]==0:
                        k=k+1
                    left=left+1
                    count=count-1
                count=count+1
                k=k-1
            if count>max_len:
                max_len=count
            right=right+1
        return max_len


        