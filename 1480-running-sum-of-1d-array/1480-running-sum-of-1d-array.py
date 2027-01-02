class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        res = []
        s=0
        for i in range(len(nums)):
            s=s+nums[i]
            res.append(s)
        return res
        