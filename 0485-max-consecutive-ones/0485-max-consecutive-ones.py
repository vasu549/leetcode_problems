class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        # nums=''.join(map(str,nums))
        # nums=str(nums)
        # nums=nums.split('0')
        # l=[len(i) for i in nums]
        # return max(l)*1
        """ optimal solution """
        count =0
        max_count=0
        for i in range(0,len(nums)):
            if nums[i]==1:
                count=count+1
            else:
                max_count=max(max_count,count)
                count=0
        return max(max_count,count)

