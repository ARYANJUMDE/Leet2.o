class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        x={5:0,10:0,20:0}
        for i in range(len(bills)):
            if bills[i]==5:
                x[5]=x[5]+1
            if bills[i]==10:
                if x[5]!=0:
                    x[5]=x[5]-1
                    x[10]=x[10]+1
                else:
                    return False
            if bills[i]==20:
                if x[5]!=0 and x[10]!=0:
                    x[5]=x[5]-1
                    x[10]=x[10]-1
                elif x[5]>=3:
                    x[5]=x[5]-3
                else:
                    return False
        return True