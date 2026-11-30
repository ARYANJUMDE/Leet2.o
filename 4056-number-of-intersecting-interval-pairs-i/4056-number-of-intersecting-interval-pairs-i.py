class Solution:
    def countIntersectingIntervals(self, intervals: list[list[int]]) -> int:
        intervals=sorted(intervals,key=lambda x:x[0])
        count=0
        for i in range(len(intervals)):
            for j in range(i+1,len(intervals)):
                if intervals[i][1]>=intervals[j][0]:
                    count=count+1
                else:
                    break
        return count

        