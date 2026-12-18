class Solution(object):
    def maxProfit(self, prices):
        min_price = prices[0]
        max_profit = 0
        current_profit = 0


        for i in range(1,len(prices)):
            if min_price > prices[i] :
                min_price = prices[i]
            
            current_profit = prices[i] - min_price
            if max_profit < current_profit :
                max_profit = current_profit
        
        if max_profit > 0:
            return max_profit
        else:
            return 0


