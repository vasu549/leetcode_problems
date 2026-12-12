class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        d={}
        for h,n in zip(heights,names):
            d[h]=n
        k=sorted(d)
        res=[]
        for i in k[::-1]:
            res.append(d[i])
        return res
        