class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_diff=float('-inf')
        curr_diff=0
        left=0
        right=0
        while right<len(prices):
            if prices[left]>prices[right]:
                left=right
            else:
                curr_diff=prices[right]-prices[left]
                if curr_diff>max_diff:
                    max_diff=curr_diff
            right=right+1
        return max_diff
        

        