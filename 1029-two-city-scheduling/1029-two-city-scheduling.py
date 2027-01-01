class Solution:
    def twoCitySchedCost(self, costs: list[list[int]]) -> int:
        x=[]
        for i in range(len(costs)):
            x.append([costs[i][0],costs[i][1],costs[i][0]-costs[i][1]])
        x=sorted(x,key=lambda x:x[2])
        cost=0
        for i in range(len(x)//2):
            cost=cost+x[i][0]
        for j in range(len(x)//2,len(x)):
            cost=cost+x[j][1]
        return cost
