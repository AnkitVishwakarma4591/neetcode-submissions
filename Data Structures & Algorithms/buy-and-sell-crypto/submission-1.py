class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        bestBuy = prices[0]

        for price in prices:
            if price < bestBuy:
                bestBuy = price
            elif price - bestBuy > maxProfit:
                maxProfit = price - bestBuy
                
        return maxProfit