class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_buy = prices[0]
        max_profit = 0

        for price in prices[1:]:
            if price < min_buy:
                min_buy = price
            else:
                if price - min_buy > max_profit:
                    max_profit = price - min_buy
        return max_profit
        