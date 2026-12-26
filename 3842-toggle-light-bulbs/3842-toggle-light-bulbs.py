class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        t=[]
        x=list(set(bulbs))
        for i in range(len(x)):
            if bulbs.count(x[i])%2!=0:
                t.append(x[i])
        t.sort()
        return t

        