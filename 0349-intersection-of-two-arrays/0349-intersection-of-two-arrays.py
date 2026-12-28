class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        res = set()
        for i in nums1:
            if i in nums2:
                res.add(i)
        return list(res)
        