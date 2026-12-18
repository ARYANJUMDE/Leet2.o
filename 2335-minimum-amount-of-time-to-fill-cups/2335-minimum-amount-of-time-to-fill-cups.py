class Solution:
    def fillCups(self, amount: list[int]) -> int:
        count=0
        amount.sort(reverse=True)
        while len(amount)>0:
            if amount[0]!=0:
                amount[0]=amount[0]-1
                count=count+1
            if len(amount)>1:
                if amount[1]!=0:
                    amount[1]=amount[1]-1
            if len(amount)>0:
                if amount[-1]==0:
                    amount.pop()
            amount.sort(reverse=True)
        return count
            



        