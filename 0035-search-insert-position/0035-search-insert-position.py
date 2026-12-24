class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        n=len(nums)
        ans = 0
        for i in range(0,n):
            if target>nums[i]:
                ans+=1
        return ans
        
        