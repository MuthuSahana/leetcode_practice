class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        low=float('inf')
        best=0
        for i in prices:
            best=max(best,i-low)
            low=min(low,i)
        return best
        