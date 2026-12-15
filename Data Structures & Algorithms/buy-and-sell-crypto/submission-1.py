class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProf = 0
        l = 0
        for r in range(1, len(prices)):
            if prices[r] < prices[l]:
                l = r
            else:
                if prices[r] - prices[l] > maxProf:
                    maxProf = prices[r] - prices[l]
        return maxProf