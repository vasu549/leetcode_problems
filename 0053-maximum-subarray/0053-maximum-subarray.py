class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        maxii=float('-inf')
        n=len(nums)
        total=0
        for i in range(0,n):
            # total=0
            total=total+nums[i]
            maxii=max(maxii,total)
            if total<0:
                total=0
        return maxii




        