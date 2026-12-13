class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        nums=''.join(map(str,nums))
        nums=str(nums)
        nums=nums.split('0')
        l=[len(i) for i in nums]
        return max(l)*1