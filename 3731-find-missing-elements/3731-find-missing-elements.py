class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        hashmap=[]
        for i in range(min(nums),max(nums)+1):
            if i in nums:
                continue
            else:
                hashmap.append(i)
        return hashmap


        