class Solution:
    def isPossibleToSplit(self, nums: List[int]) -> bool:
        hashmap=Counter(nums)
        for i in hashmap.values():
            if i>2:
                return False
        return True

        