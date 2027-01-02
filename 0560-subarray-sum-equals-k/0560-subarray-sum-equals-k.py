class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix=[0]
        for i in range(len(nums)):
            prefix.append(nums[i]+prefix[-1])
        d={0:1}
        count=0
        for i in range(1,len(prefix)):
            target=prefix[i]-k
            if target in d:
                count=count+d[target]
            if prefix[i] not in d:
                d[prefix[i]]=1
            else:
                d[prefix[i]]=d[prefix[i]]+1
        return count 

        # prefix=[]
        # for i in range(len(nums)):
        #     if len(prefix)==0:
        #         prefix.append(nums[i])
        #     else:
        #         prefix.append(nums[i]+prefix[-1])
        # # left=0
        # right=0
        # curr_sum=0
        # count=0
        # while right<len(prefix):
        #     curr_sum=curr_sum+prefix[right]
        #     if curr_sum==k:
        #         count=count+1
        #     if curr_sum>k:
        #         while curr_sum>k:
        #             curr_sum=curr_sum-prefix[left]
        #             left=left+1
        #             if curr_sum==k:
        #                 count=count+1
        #     right=right+1
        # return count