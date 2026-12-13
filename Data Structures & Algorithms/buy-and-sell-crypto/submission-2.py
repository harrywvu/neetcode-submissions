class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        curr = prices[0]
        best = 0

        for p in prices:
            
            if p < curr:
                curr = p

            best = max(best, p - curr)

        return best