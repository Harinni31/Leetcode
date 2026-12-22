class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        profit=0
        minnum=prices[0]
        for num in prices:
           minnum=min(minnum,num)
           profit=max(profit,num-minnum)
        return profit
            
    """
     for num in prices:
            if minnum>num:
                minnum=num
            price=num-minnum
            if(profit<price):
                profit=price
        return profit
    """   