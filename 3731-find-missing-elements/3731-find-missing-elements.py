class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        # hashmap=[]
        # for i in range(min(nums),max(nums)+1):
        #     if i in nums:
        #         continue
        #     else:
        #         hashmap.append(i)
        # return hashmap
        freq={}
        res=[]
        for i in range(min(nums),max(nums)+1):
            freq[i]=0
        for ele in nums:
            freq[ele]=1
        for k,v in freq.items():
            if v==0:
                res.append(k)
        return res




        