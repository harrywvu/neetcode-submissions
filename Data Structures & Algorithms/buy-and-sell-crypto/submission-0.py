class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        curr = prices[0]
        profits = []

        for p in prices:
            
            # check if p is less than curr
            if p < curr:
                curr = p

            #check profit
            profit = p - curr

            if profit >= 1:
                profits.append(profit)

        if profits:
            return max(profits)    
        else:
            return 0