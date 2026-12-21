class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        # brute force solution

        # n=len(nums)
        # for i in range(0,n+1):
        #     if i not in nums:
        #         return i

        # better solution 

        # n=len(nums)
        # hashmap={}
        # for i in range(0,n+1):
        #     hashmap[i]=0
        # for ele in nums:
        #     hashmap[ele]=1
        # for key,value in hashmap.items():
        #     if value==0:
        #         return key

        # optimal solution 
        n=len(nums)
        return int(n*((n+1)/2)-sum(nums))

