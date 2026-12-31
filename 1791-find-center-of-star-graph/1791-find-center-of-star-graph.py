class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        t1=edges[0][0]
        t2=edges[0][1]
        for i in range(1,len(edges)):
            if t1!=edges[i][0] and t1!=edges[i][1]:
                return t2
        return t1
        