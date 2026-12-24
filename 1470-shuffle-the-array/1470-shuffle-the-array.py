class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        l1=nums[0:n]
        l2=nums[n:]
        res =[]
        for ele1,ele2 in zip(l1,l2):
            res.append(ele1)
            res.append(ele2)
        return res
        