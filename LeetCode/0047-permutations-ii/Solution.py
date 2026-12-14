class Solution:
    def permuteUnique(self, nums: list[int]) -> list[list[int]]:
        nums.sort()

        ans = []
        curr = []
        used = [False]*len(nums)

        def backt():
            if len(curr) == len(nums):
                ans.append(curr.copy())
                return 
            
            for i in range(len(nums)):
                if used[i]:
                    continue
                
                if i > 0 and nums[i] == nums[i-1] and not used[i-1]:
                    continue
                
                used[i] = True
                curr.append(nums[i])

                backt()

                curr.pop()
                used[i] = False
        backt()
        return ans