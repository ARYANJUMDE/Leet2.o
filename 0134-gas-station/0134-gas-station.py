class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        y=[]
        for i in range(len(gas)):
            y.append(gas[i]-cost[i])
        if sum(y)<0:
            return -1
        sum1=0
        index=0
        for i in range(len(y)):
            sum1=sum1+y[i]
            if sum1<0:
                index=i+1
                sum1=0
        return index


        