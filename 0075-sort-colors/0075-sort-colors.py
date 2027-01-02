class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zero=0
        one=0
        two=0
        # two=0
        n=len(nums)
        for i in range(0,n):
            if nums[i]==0:
                zero = zero+1
            elif nums[i]==1:
                one =one +1
            else:
                two= two +1
        for i in range(0,zero):
            nums[i]=0
        for i in range(zero,zero+one):
            nums[i]=1
        for i in range(zero+one,zero+one+two):
            nums[i]=2

            