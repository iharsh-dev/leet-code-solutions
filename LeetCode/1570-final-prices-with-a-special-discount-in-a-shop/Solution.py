class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        n = len(prices)
        ans = [0]*n
        for i in range(n):
            discount = 0
            for j in range(i + 1,n):
                if prices[j] <= prices[i]:
                    discount = prices[j]
                    break
            ans[i] = prices[i] - discount
        
        return ans