class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        if not prices:
            return 0

        running_lowest = prices[0]
        profit = 0 


        for each in prices[1:]:

            if each < running_lowest :
                running_lowest = each

            current_profit = each - running_lowest

            if current_profit > profit:
                profit = current_profit
            
        return profit


        