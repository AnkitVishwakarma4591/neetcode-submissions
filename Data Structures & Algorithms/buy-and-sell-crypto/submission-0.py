class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best_buy = prices[0]
        max_price = 0

        for price in prices:
            if price < best_buy:
                best_buy = price
            elif price - best_buy > max_price:
                max_price = price - best_buy
        
        return max_price