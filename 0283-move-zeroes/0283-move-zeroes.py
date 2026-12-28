class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        t=len(nums)
        p=nums.count(0)
        i=0
        while p>0:
            if nums[i]==0:
                nums.pop(i)
                nums.append(0)
                p=p-1
                i=i
            else:
                i=i+1

            

        