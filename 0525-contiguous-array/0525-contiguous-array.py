class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        prefix=[0]
        for i in range(len(nums)):
            if nums[i]==0:
                prefix.append(prefix[-1]-1)
            else:
                prefix.append(prefix[-1]+1)
        max_len=float('-inf')
        d={0:0}
        curr_len=0
        for i in range(1,len(prefix)):
            if prefix[i] not in d:
                d[prefix[i]]=i
            else:
                curr_len=i-d[prefix[i]]
                if curr_len>max_len:
                    max_len=curr_len
        if max_len==float('-inf'):
            return 0
        return max_len


        
        