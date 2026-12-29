class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        hashmap={}
        for i in nums:
                hashmap[i]=0
        j=0
        for i in hashmap.keys():
            nums[j]=i
            j=j+1
        return j
        
        