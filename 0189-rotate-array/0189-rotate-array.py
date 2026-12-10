class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        if k>len(nums):
            remainder=k%len(nums)
            nums[:]=nums[-remainder:]+nums[0:-remainder]
            return nums
        else:
            nums[:]=nums[-k:]+nums[0:-k]
            
        


        