class Solution:
    def minimumAbsDifference(self, arr: list[int]) -> list[list[int]]:
        n = len(arr)
        arr.sort()
        ans = []
        diff = max(arr) - min(arr)
        for i in range(n - 1):
            if diff > arr[i + 1] - arr[i]:
                ans.clear()
                ans.append([arr[i],arr[i+1]])
                diff = arr[i + 1] - arr[i]
            elif diff == arr[i+1] - arr[i]:
                ans.append([arr[i],arr[i+1]])
        
        return ans
