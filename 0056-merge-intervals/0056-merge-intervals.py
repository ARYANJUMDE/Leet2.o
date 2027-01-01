class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals=sorted(intervals,key=lambda x:x[0])
        t=len(intervals)
        if t==1:
            return intervals
        x=[intervals[0]]
        for i in range(2,len(intervals)+1):
            if x[-1][1]>=intervals[i-1][0]:
                x[-1]=[x[-1][0],max(x[-1][1],intervals[i-1][1])]
            else:
                x.append(intervals[i-1])
        return x
