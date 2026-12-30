class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        hashmap={}
        n=len(nums)
        for i in range(0,n):
            if nums[i] in hashmap:
                index=hashmap[nums[i]]
                if (i-index)<=k:
                    return True
            hashmap[nums[i]]=i
        return False