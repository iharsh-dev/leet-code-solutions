class Solution:
    def generateMatrix(self, n: int) -> list[list[int]]:
        ans = [[0 for i in range(n)] for i in range(n)]
        up = 0
        count = 0
        while True:
            if count >= n*n:
                break
            for i in range(up,n-up):
                count+=1
                ans[up][i] = count
            if count >= n*n:
                break
            for j in range(up+1,n-up-1):
                count+=1
                ans[j][n - up - 1] = count
            if count >= n*n:
                break
            for i in range(n-1-up,up-1,-1):
                count+=1
                ans[n - up - 1][i] = count
            if count >= n*n:
                break
            for j in range(n-1-up - 1,up,-1):
                count+=1
                ans[j][up] = count 
            up+=1
        return ans