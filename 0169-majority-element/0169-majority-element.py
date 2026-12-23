class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        hashmap=Counter(nums)
        n=len(nums)
        m=n//2
        for key,val in hashmap.items():
            if val>m:
                return key
        