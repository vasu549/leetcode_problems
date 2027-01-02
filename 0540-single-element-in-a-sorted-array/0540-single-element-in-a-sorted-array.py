class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        hashmap=Counter(nums)
        for key,val in hashmap.items():
            if val==1:
                return key
        