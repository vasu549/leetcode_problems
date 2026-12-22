class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # l=[]
        # for i in range(len(nums)):
        #     for j in range(i+1,len(nums)):
        #         if target == nums[i]+nums[j]: 
        #             return i,j
        hashmap={}
        for i in range(0,len(nums)):
            rem=target-nums[i]
            if rem in hashmap:
                return [hashmap[rem],i]
            hashmap[nums[i]]=i


                    
        